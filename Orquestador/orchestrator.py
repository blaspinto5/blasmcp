#!/usr/bin/env python3
"""
orchestrator.py -- Orquestador Claude (cerebro) + Codex (operador)

Automatiza el ciclo de trabajo ya definido en el vault (AI-Roles-and-Relationships.md):

    1. Claude planifica: convierte un objetivo de Blas en una instruccion
       tecnica concreta, acotada y con criterios de aceptacion.
    2. Codex ejecuta: corre `codex exec` de forma no interactiva sobre esa
       instruccion, dentro de un sandbox explicito.
    3. Claude audita (opcional): revisa la salida de Codex y da un veredicto.
    4. El script registra automaticamente una entrada en
       Claude-Codex-Handoff.md siguiendo AI-Collaboration-Rules.md y
       Obsidian-Graph-Style-Protocol.md (ID, metadata, callouts, wikilinks,
       tags, fila en el indice cronologico y nodo en Handoffs/).

Ver README.md en esta misma carpeta para instalacion, configuracion y
ejemplos de uso.

Seguridad por defecto (coherente con AI-Collaboration-Rules.md, Regla 5):
    - sandbox de Codex = "read-only" salvo que se pase --allow-write
    - nunca se habilita "danger-full-access" desde este script
    - nada se escribe en el vault en modo --dry-run
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Optional

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("America/Santiago")
except Exception:  # pragma: no cover - fallback si falta tzdata
    TZ = None

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_CONFIG_PATH = SCRIPT_DIR / "orquestador.config.json"

ACTOR_WIKILINKS = {
    "claude-cowork": "[[Atlas/Actores/Claude Cowork]]",
    "claude-code": "[[Atlas/Actores/Claude Code]]",
    "codex": "[[Atlas/Actores/Codex]]",
}

ACTOR_DISPLAY = {
    "claude-cowork": "Claude Cowork",
    "claude-code": "Claude Code",
    "codex": "Codex",
}

ACTOR_TAGS = {
    "claude-cowork": "actor/claude-cowork",
    "claude-code": "actor/claude-code",
    "codex": "actor/codex",
}

ALLOWED_SANDBOX = {"read-only", "workspace-write"}


def now_local() -> datetime:
    return datetime.now(TZ) if TZ else datetime.now()


# ---------------------------------------------------------------------------
# Configuracion
# ---------------------------------------------------------------------------

@dataclass
class Config:
    vault_path: Path
    handoff_file: Path
    handoffs_dir: Path
    repo_path: Path
    claude_model_planner: str = "claude-sonnet-5"
    claude_model_reviewer: str = "claude-sonnet-5"
    sandbox: str = "read-only"
    actor: str = "claude-cowork"
    proyecto: Optional[str] = None
    allow_write: bool = False
    allow_commands: bool = False

    @classmethod
    def load(cls, path: Path) -> "Config":
        if not path.exists():
            raise SystemExit(
                f"No encontre el archivo de configuracion: {path}\n"
                f"Copia config.example.json a orquestador.config.json (misma carpeta) "
                f"y ajusta las rutas a tu maquina."
            )
        data = json.loads(path.read_text(encoding="utf-8"))
        vault_path = Path(data["vault_path"])
        sandbox = data.get("sandbox", "read-only")
        if sandbox not in ALLOWED_SANDBOX:
            raise SystemExit(f"sandbox invalido en config: {sandbox!r} (usa {ALLOWED_SANDBOX})")
        return cls(
            vault_path=vault_path,
            handoff_file=vault_path / "Claude-Codex-Handoff.md",
            handoffs_dir=vault_path / "Handoffs",
            repo_path=Path(data["repo_path"]),
            claude_model_planner=data.get("claude_model_planner", "claude-sonnet-5"),
            claude_model_reviewer=data.get("claude_model_reviewer", "claude-sonnet-5"),
            sandbox=sandbox,
            actor=data.get("actor", "claude-cowork"),
            proyecto=data.get("proyecto"),
            allow_write=bool(data.get("allow_write", False)),
            allow_commands=bool(data.get("allow_commands", False)),
        )

    def effective_sandbox(self) -> str:
        if self.allow_write and self.sandbox == "read-only":
            return "workspace-write"
        return self.sandbox


# ---------------------------------------------------------------------------
# Paso 1: planificacion (Claude = cerebro)
# ---------------------------------------------------------------------------

PLANNER_SYSTEM_PROMPT = """Eres el modulo planificador de un orquestador Claude-Codex.
Tu rol es "cerebro": analizas el objetivo de Blas, defines estrategia y dejas
una instruccion concreta, acotada y autosuficiente para que Codex (operador
tecnico) la ejecute sin necesitar mas contexto.
Responde EXCLUSIVAMENTE con un objeto JSON valido, sin texto fuera de el, con
este esquema:
{
  "resumen_estrategico": "string, una frase",
  "instruccion_para_codex": "string, instruccion completa en imperativo",
  "archivos_o_carpetas_relevantes": ["string", "..."],
  "restricciones": ["string", "..."],
  "criterios_de_aceptacion": ["string", "..."],
  "riesgos": ["string", "..."]
}"""


def _parse_json_block(text: str) -> dict:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise SystemExit(f"No encontre un bloque JSON en la respuesta:\n{text}")
    return json.loads(match.group(0))


def plan_with_claude_api(objetivo: str, config: Config) -> dict:
    try:
        import anthropic
    except ImportError as exc:
        raise SystemExit(
            "Falta el paquete 'anthropic'. Instala con: pip install anthropic"
        ) from exc

    client = anthropic.Anthropic()  # lee ANTHROPIC_API_KEY del entorno
    resp = client.messages.create(
        model=config.claude_model_planner,
        max_tokens=1500,
        system=PLANNER_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Objetivo de Blas:\n{objetivo}"}],
    )
    return _parse_json_block(resp.content[0].text)


def plan_manually(objetivo: str) -> dict:
    """Modo sin API key: Blas pega en una sesion interactiva de Claude
    (Cowork o Code) el prompt de abajo y despues pega aqui la respuesta."""
    prompt = PLANNER_SYSTEM_PROMPT + f"\n\nObjetivo de Blas:\n{objetivo}\n"
    print("\n--- Copia este prompt en una sesion de Claude (Cowork o Code) ---\n")
    print(prompt)
    print("\n--- Pega abajo la respuesta JSON completa de Claude y deja una linea vacia para terminar ---\n")
    lines: list[str] = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "" and lines:
            break
        lines.append(line)
    return _parse_json_block("\n".join(lines))


# ---------------------------------------------------------------------------
# Paso 2: ejecucion (Codex = operador)
# ---------------------------------------------------------------------------

def run_codex(instruccion: str, config: Config) -> dict:
    """Ejecuta `codex exec --json` de forma no interactiva y devuelve un
    resumen parseado del stream JSONL. Requiere que el binario `codex` este
    instalado, autenticado y en el PATH de esta terminal."""
    sandbox = config.effective_sandbox()
    cmd = ["codex", "exec", "--json", "--sandbox", sandbox, instruccion]

    try:
        proc = subprocess.run(
            cmd,
            cwd=str(config.repo_path),
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    except FileNotFoundError as exc:
        raise SystemExit(
            "No pude encontrar el comando 'codex' en el PATH. "
            "Instala/autentica Codex CLI antes de usar el orquestador."
        ) from exc

    events = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue

    def items_of_type(item_type: str) -> list[dict]:
        return [
            e["item"]
            for e in events
            if e.get("type") == "item.completed" and e.get("item", {}).get("type") == item_type
        ]

    agent_messages = [i.get("text", "") for i in items_of_type("agent_message")]
    commands = [i.get("command", "") for i in items_of_type("command_execution")]
    file_changes = items_of_type("file_change")
    turn_failed = any(e.get("type") == "turn.failed" for e in events)

    return {
        "returncode": proc.returncode,
        "sandbox_usado": sandbox,
        "stderr_tail": "\n".join(proc.stderr.splitlines()[-30:]),
        "agent_messages": agent_messages,
        "commands": commands,
        "file_changes": file_changes,
        "failed": turn_failed or proc.returncode != 0,
        "raw_events": events,
    }


# ---------------------------------------------------------------------------
# Paso 3: auditoria opcional (Claude = auditor)
# ---------------------------------------------------------------------------

REVIEWER_SYSTEM_PROMPT = """Eres el modulo auditor de un orquestador Claude-Codex.
Recibes el resultado de una ejecucion de Codex y decides el estado de la tarea.
Responde EXCLUSIVAMENTE con un objeto JSON valido, sin texto fuera de el:
{
  "veredicto": "aceptado" | "requiere_correccion" | "riesgo",
  "resultado": "string breve",
  "pendientes": ["string", "..."],
  "siguiente_accion": "string"
}"""


def review_with_claude_api(plan: dict, codex_result: dict, config: Config) -> dict:
    import anthropic

    client = anthropic.Anthropic()
    payload = {
        "instruccion_dada": plan.get("instruccion_para_codex", ""),
        "criterios_de_aceptacion": plan.get("criterios_de_aceptacion", []),
        "mensajes_de_codex": codex_result["agent_messages"],
        "comandos_ejecutados": codex_result["commands"],
        "fallo_de_proceso": codex_result["failed"],
    }
    resp = client.messages.create(
        model=config.claude_model_reviewer,
        max_tokens=800,
        system=REVIEWER_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": json.dumps(payload, ensure_ascii=False)}],
    )
    return _parse_json_block(resp.content[0].text)


# ---------------------------------------------------------------------------
# Paso 4: registro en el vault (handoff + nodo grafico)
# ---------------------------------------------------------------------------

def next_handoff_id(config: Config, actor_key: str, now: datetime) -> str:
    date_part = now.strftime("%Y%m%d")
    time_part = now.strftime("%H%M%S")
    actor_upper = actor_key.upper()
    text = config.handoff_file.read_text(encoding="utf-8")
    existing = re.findall(rf"HANDOFF-{date_part}-\d{{6}}-{actor_upper}-(\d{{4}})", text)
    seq = max((int(n) for n in existing), default=0) + 1
    return f"HANDOFF-{date_part}-{time_part}-{actor_upper}-{seq:04d}"


def node_filename(actor_display: str, handoff_id: str, now: datetime) -> str:
    return f"{actor_display} - {now.strftime('%Y-%m-%d %H-%M')} - {handoff_id}"


def render_entry(
    handoff_id: str,
    now: datetime,
    actor_key: str,
    node_name: str,
    responds_to: Optional[str],
    proyecto: Optional[str],
    plan: dict,
    codex_result: dict,
    review: Optional[dict],
) -> str:
    actor_link = ACTOR_WIKILINKS.get(actor_key, actor_key)
    failed = codex_result["failed"]
    estado_link = "[[Atlas/Estados/Bloqueado]]" if failed else "[[Atlas/Estados/Listo]]"
    estado_tag = "estado/bloqueado" if failed else "estado/listo"

    riesgos = plan.get("riesgos") or ["ninguno detectado por el planificador"]
    criterios = plan.get("criterios_de_aceptacion") or []
    veredicto = (review or {}).get("veredicto", "sin-revision-automatica")
    pendientes = (review or {}).get("pendientes") or []
    siguiente = (review or {}).get("siguiente_accion", "Blas o Claude deciden el proximo paso")

    msgs = codex_result["agent_messages"][:5]
    lines_msgs = "\n".join(f"> - {m}" for m in msgs) if msgs else "> - (sin mensajes de agente)"
    cmds = codex_result["commands"][:10]
    lines_cmds = "\n".join(f"> - `{c}`" for c in cmds) if cmds else "> - (sin comandos registrados)"

    metadata_extra = ""
    if responds_to:
        metadata_extra += f"- responds_to: {responds_to}\n"
    if proyecto:
        metadata_extra += f"- proyecto: [[{proyecto}]]\n"

    conexiones_proyecto = f"- proyecto: [[{proyecto}]]\n" if proyecto else ""

    entry = f"""## {handoff_id}

metadata:

- created_at: {now.strftime('%Y-%m-%d %H:%M')} America/Santiago
- actor: {actor_link}
- nodo_grafico: [[Handoffs/{node_name}]]
{metadata_extra}- estado: {estado_link}
- prioridad: normal
- tags: #ai/handoff #{ACTOR_TAGS.get(actor_key, 'actor/desconocido')} #orquestador/claude-codex #{estado_tag}

> [!summary] Pulso
> Orquestador automatico: Claude planifico y Codex ejecuto la tarea. Veredicto: {veredicto}.

> [!abstract] Contexto
> - objetivo: {plan.get('resumen_estrategico', '')}
> - instruccion_a_codex: {plan.get('instruccion_para_codex', '')}
> - sandbox_usado: {codex_result['sandbox_usado']}

> [!quote] Mensajes de Codex
{lines_msgs}

> [!warning] Riesgos y comandos ejecutados
> riesgos: {"; ".join(riesgos)}
{lines_cmds}

> [!success] Verificacion
> - criterios_de_aceptacion: {"; ".join(criterios) if criterios else "no definidos por el planificador"}
> - resultado: {"fallo de proceso" if failed else "ejecutado sin error de proceso"}

> [!todo] Siguiente movimiento
> - pendientes: {"; ".join(pendientes) if pendientes else "ninguno reportado"}
> - accion_siguiente: {siguiente}

conexiones:

- actor: {actor_link}
- nodo_grafico: [[Handoffs/{node_name}]]
- contraparte: [[Atlas/Actores/Codex]]
- concepto: [[Atlas/Conceptos/MCP]]
- protocolo: [[Atlas/Protocolos/Handoff]]
{conexiones_proyecto}"""
    return entry.strip("\n")


def render_node_file(handoff_id: str, node_name: str) -> str:
    return f"""---
tags:
  - ai/handoff-node
---

# {node_name}

Ver entrada completa en [[Claude-Codex-Handoff#{handoff_id}]].
"""


def insert_index_row(text: str, row: str) -> str:
    lines = text.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == "## Indice cronologico")
    except StopIteration:
        raise SystemExit("No encontre la seccion '## Indice cronologico' en el handoff.")

    last_table_line = None
    i = start
    while i < len(lines):
        if lines[i].startswith("|"):
            last_table_line = i
        elif last_table_line is not None and lines[i].strip() == "":
            break
        i += 1
    if last_table_line is None:
        raise SystemExit("No encontre la tabla del indice cronologico.")

    lines.insert(last_table_line + 1, row)
    result = "\n".join(lines)
    return result + "\n" if text.endswith("\n") else result


def write_handoff_entry(config: Config, handoff_id: str, node_name: str, row: str, entry: str) -> None:
    text = config.handoff_file.read_text(encoding="utf-8")
    text = insert_index_row(text, row)
    text = text.rstrip("\n") + "\n\n---\n\n" + entry + "\n"
    config.handoff_file.write_text(text, encoding="utf-8")

    config.handoffs_dir.mkdir(parents=True, exist_ok=True)
    node_path = config.handoffs_dir / f"{node_name}.md"
    node_path.write_text(render_node_file(handoff_id, node_name), encoding="utf-8")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Orquestador Claude (cerebro) + Codex (operador) sobre el vault blasmcp."
    )
    parser.add_argument("objetivo", help="Objetivo o tarea que Blas quiere lograr.")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH,
                         help="Ruta al archivo de configuracion JSON.")
    parser.add_argument("--manual-plan", action="store_true",
                         help="No llama a la API de Claude: permite pegar la planificacion a mano.")
    parser.add_argument("--no-review", action="store_true",
                         help="Omite la auditoria automatica de Claude sobre el resultado de Codex.")
    parser.add_argument("--allow-write", action="store_true",
                         help="Permite que Codex escriba en el repo (sandbox workspace-write en vez de read-only).")
    parser.add_argument("--responds-to", default=None,
                         help="ID HANDOFF al que responde esta entrada, si aplica.")
    parser.add_argument("--dry-run", action="store_true",
                         help="Corre todo el flujo con datos de prueba, sin llamar a Codex/Claude ni escribir el vault.")
    return parser


def main(argv: Optional[list[str]] = None) -> None:
    args = build_arg_parser().parse_args(argv)
    config = Config.load(args.config)
    if args.allow_write:
        config.allow_write = True

    print(f"[1/4] Planificando con Claude ({'manual' if args.manual_plan else 'API'})...")
    if args.dry_run:
        plan = {
            "resumen_estrategico": "[DRY RUN] resumen de prueba",
            "instruccion_para_codex": "[DRY RUN] instruccion de prueba, no se ejecuta nada real",
            "archivos_o_carpetas_relevantes": [],
            "restricciones": [],
            "criterios_de_aceptacion": ["dry run"],
            "riesgos": [],
        }
    elif args.manual_plan:
        plan = plan_manually(args.objetivo)
    else:
        plan = plan_with_claude_api(args.objetivo, config)

    print("Instruccion para Codex:\n  " + plan.get("instruccion_para_codex", ""))

    print(f"[2/4] Ejecutando con Codex (sandbox={config.effective_sandbox()})...")
    if args.dry_run:
        codex_result = {
            "returncode": 0,
            "sandbox_usado": "read-only (dry-run, Codex no fue invocado)",
            "stderr_tail": "",
            "agent_messages": ["[DRY RUN] Codex no fue invocado realmente."],
            "commands": [],
            "file_changes": [],
            "failed": False,
            "raw_events": [],
        }
    else:
        codex_result = run_codex(plan["instruccion_para_codex"], config)

    review: Optional[dict]
    if args.dry_run:
        review = {
            "veredicto": "dry-run",
            "resultado": "simulado",
            "pendientes": [],
            "siguiente_accion": "correr sin --dry-run cuando este listo",
        }
    elif not args.no_review:
        print("[3/4] Auditando resultado con Claude...")
        review = review_with_claude_api(plan, codex_result, config)
    else:
        review = None

    print("[4/4] Registrando entrada en el handoff del vault...")
    now = now_local()
    actor_key = config.actor
    handoff_id = next_handoff_id(config, actor_key, now) if not args.dry_run else (
        f"HANDOFF-{now.strftime('%Y%m%d-%H%M%S')}-{actor_key.upper()}-DRYRUN"
    )
    actor_display = ACTOR_DISPLAY.get(actor_key, actor_key)
    node_name = node_filename(actor_display, handoff_id, now)

    entry = render_entry(
        handoff_id=handoff_id,
        now=now,
        actor_key=actor_key,
        node_name=node_name,
        responds_to=args.responds_to,
        proyecto=config.proyecto,
        plan=plan,
        codex_result=codex_result,
        review=review,
    )
    resumen_corto = plan.get("resumen_estrategico", "")[:80]
    row = f"| {now.strftime('%Y-%m-%d %H:%M')} | {ACTOR_WIKILINKS.get(actor_key, actor_key)} | {handoff_id} | [[Handoffs/{node_name}]] | {resumen_corto} |"

    if args.dry_run:
        print("\n--- DRY RUN: no se escribio nada en el vault. Vista previa de la entrada: ---\n")
        print(entry)
        print("\nFila de indice que se habria insertado:")
        print(row)
        return

    write_handoff_entry(config, handoff_id, node_name, row, entry)
    print(f"Listo. Entrada {handoff_id} registrada en {config.handoff_file}")
    print(f"Nodo creado en {config.handoffs_dir / (node_name + '.md')}")

    if codex_result["failed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
