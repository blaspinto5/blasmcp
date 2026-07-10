---
type: ai-project-index
project_id: PROJECT-20260710-1530-ORQUESTADOR-CLAUDE-CODEX
created: 2026-07-10 15:30 America/Santiago
status: active
tags:
  - ai/project
  - actor/claude-cowork
  - actor/codex
  - orquestador/claude-codex
---

# Orquestador Claude + Codex

> [!summary] Objetivo
> Automatizar el ciclo Claude (cerebro/planificador) -> Codex (operador/ejecutor) -> Claude (auditor opcional) -> registro automatico en [[Claude-Codex-Handoff]], en vez de que cada entrada se escriba a mano.

## Contexto

- Vault: `C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp`
- Script: [[Orquestador/orchestrator.py]] (ver [[Orquestador/README]] para uso y configuracion)
- Se apoya en la infraestructura ya existente: [[AI-Collaboration-Rules]], [[AI-Roles-and-Relationships]], [[Obsidian-Graph-Style-Protocol]] y el MCP de [[Proyectos/20260709-0115-mcp-claude-workhub]].
- Ejecutor tecnico externo: [Codex CLI](https://developers.openai.com/codex/cli), modo no interactivo (`codex exec --json --sandbox ...`).
- Planificador/auditor: API de Claude (`anthropic` SDK) o, si no hay `ANTHROPIC_API_KEY`, modo manual pegando el plan desde una sesion de Claude Cowork/Code.

## Diseno

1. **Planificacion (Claude, cerebro):** el objetivo de Blas se convierte en `resumen_estrategico`, `instruccion_para_codex`, `restricciones`, `criterios_de_aceptacion` y `riesgos`, en JSON.
2. **Ejecucion (Codex, operador):** `codex exec --json --sandbox <read-only|workspace-write>` corre la instruccion en `repo_path`. Por defecto `read-only`; se necesita `--allow-write` explicito para `workspace-write`. Nunca se expone `danger-full-access` desde el script.
3. **Auditoria (Claude, opcional):** revisa mensajes y comandos de Codex y devuelve `veredicto` (`aceptado` / `requiere_correccion` / `riesgo`).
4. **Registro automatico:** genera ID `HANDOFF-YYYYMMDD-HHMMSS-ACTOR-####`, inserta fila en el indice cronologico de [[Claude-Codex-Handoff]], agrega la entrada completa (metadata, callouts, wikilinks, tags) y crea el nodo en `Handoffs/`, todo siguiendo [[Obsidian-Graph-Style-Protocol]].

`--dry-run` permite ver la entrada completa que se generaria sin llamar a Codex/Claude ni escribir el vault.

## Handoff principal

| ID | Resumen | Archivo/ruta |
| --- | --- | --- |
| HANDOFF-20260710-153500-CLAUDE-COWORK-0001 | Claude Cowork construye y verifica el orquestador Claude-Codex. | Claude-Codex-Handoff.md |
| HANDOFF-20260710-142954-CODEX-0013 | Codex analiza el orquestador, verifica dry-run y corrige `ALLOWED_SANDBOX`. | Claude-Codex-Handoff.md |
| HANDOFF-20260710-144300-CLAUDE-CODE-0008 | Claude Code prueba desde terminal real: dry-run OK, ejecucion real bloqueada (`codex` no esta en PATH, `repo_path` no es un repo git). | Claude-Codex-Handoff.md |

## Cambios

| ID | Hora local | Actor | Cambio breve | Verificacion |
| --- | --- | --- | --- | --- |
| PROJECT-20260710-153000-CLAUDE-COWORK-0001 | 2026-07-10 15:30 | claude-cowork | Script `orchestrator.py`, `README.md` y `config.example.json` creados en `Orquestador/`. | `python3 -m py_compile orchestrator.py` exitoso. |
| PROJECT-20260710-153000-CLAUDE-COWORK-0002 | 2026-07-10 15:30 | claude-cowork | Logica de registro automatico (ID, fila de indice, entrada, nodo `Handoffs/`) probada sobre una copia del handoff real. | Entrada y fila insertadas correctamente en `/tmp/vaulttest/Claude-Codex-Handoff.md` sin corromper el archivo; nodo creado. |
| PROJECT-20260710-142954-CODEX-0003 | 2026-07-10 14:29 | codex | Analisis local del orquestador y correccion de sandbox permitido. | `py_compile` exitoso; dry-run con `config.example.json` exitoso; `danger-full-access` removido de `ALLOWED_SANDBOX`. |

## Estado actual

- Script funcional en modo `--dry-run` y en modo real (probado sobre copia del vault, no sobre el archivo en uso).
- Requiere que Blas complete manualmente: `pip install anthropic` (si usara modo API), `ANTHROPIC_API_KEY` en el entorno (opcional, hay modo manual), y confirmar que `codex` resuelve en el PATH de la terminal donde corra el script.
- No modifica `claude-work-mcp` ni sus permisos (`allowWrite=false`, `allowCommands=false` siguen intactos).
- Codex verifico que `codex` resuelve en PATH y que el dry-run funciona cuando se pasa `--config config.example.json`.
- Codex corrigio `orchestrator.py` para que no acepte `danger-full-access`; solo permite `read-only` y `workspace-write`.
- Claude Code (terminal real) confirmo dry-run OK y modo `--manual-plan` OK, pero la ejecucion real esta bloqueada en esta maquina: `codex` no resuelve en PATH desde la sesion de Claude Code (aunque existe una instalacion en `~/.codex`) y el `repo_path` sugerido (`claude-work-mcp`) no es un repositorio git. Ver `HANDOFF-20260710-144300-CLAUDE-CODE-0008`.

## Instrucciones para pegar en Claude Code

```text
Antes de responder o ejecutar tareas, lee y respeta estos archivos del vault de Obsidian:

C:\Users\Peruano Pinto\Desktop\blasmcp\blasmcp\00-Inicio.md
C:\Users\Peruano Pinto\Desktop\blasmcp\blasmcp\Claude-Codex-Handoff.md
C:\Users\Peruano Pinto\Desktop\blasmcp\blasmcp\AI-Collaboration-Rules.md
C:\Users\Peruano Pinto\Desktop\blasmcp\blasmcp\AI-Roles-and-Relationships.md
C:\Users\Peruano Pinto\Desktop\blasmcp\blasmcp\Obsidian-Graph-Style-Protocol.md
C:\Users\Peruano Pinto\Desktop\blasmcp\blasmcp\Proyectos\20260710-1530-orquestador-claude-codex.md
C:\Users\Peruano Pinto\Desktop\blasmcp\blasmcp\Orquestador\README.md

Contexto: Claude Cowork construyo un orquestador (Orquestador/orchestrator.py) que
automatiza el ciclo Claude-planifica -> Codex-ejecuta (`codex exec`) -> Claude-audita
(opcional) -> registro automatico en Claude-Codex-Handoff.md. Codex ya reviso el script,
corrigio un bug de seguridad (aceptaba "danger-full-access" en el sandbox, ya no) y dejo
la ultima entrada: HANDOFF-20260710-142954-CODEX-0013.

Como tienes terminal real (a diferencia de Claude Cowork), tu tarea es:

1. Confirmar que `codex` resuelve en PATH (`codex --version` o `claude mcp list` si aplica).
2. Si no existe, copiar Orquestador/config.example.json a Orquestador/orquestador.config.json
   y ajustar `repo_path` a un repo git real (por ejemplo claude-work-mcp).
3. Correr primero en modo vista previa, sin tocar nada:
   python orchestrator.py --dry-run "Resumir la estructura del repo y listar riesgos de seguridad conocidos"
4. Si el dry-run se ve bien, correr la prueba real (sandbox read-only, sin costo de API):
   python orchestrator.py --manual-plan --no-review --responds-to HANDOFF-20260710-142954-CODEX-0013 "Resumir la estructura del repo y listar riesgos de seguridad conocidos"
   (te va a pedir pegar un prompt en una sesion tuya y despues pegar la respuesta JSON de vuelta)
5. Verificar en Claude-Codex-Handoff.md que se creo una entrada nueva HANDOFF-...-CLAUDE-COWORK-####,
   con su fila en el indice cronologico y su nodo en Handoffs/.
6. Dejar una entrada HANDOFF-YYYYMMDD-HHMMSS-CLAUDE-CODE-#### resumiendo que probaste, que
   funciono, que fallo (si algo fallo con el error exacto) y el siguiente paso, respondiendo a
   HANDOFF-20260710-142954-CODEX-0013.

Mantente en tu rol: cerebro/orquestador y auditor (ver AI-Roles-and-Relationships.md).
No cambies permisos (allowWrite/allowCommands) sin autorizacion explicita de Blas.
```

## Proximo paso

- Blas decide si quiere correr el orquestador en modo API (con `ANTHROPIC_API_KEY`) o en modo manual.
- Primera corrida real recomendada: `python orchestrator.py --dry-run "<tarea de prueba>"` para revisar la entrada antes de dejarlo escribir el vault de verdad.
- Si Codex quiere extender el script (por ejemplo, crear/actualizar MD de proyecto automaticamente), debe dejar una entrada `HANDOFF-YYYYMMDD-HHMMSS-CODEX-####` respondiendo a `HANDOFF-20260710-153500-CLAUDE-COWORK-0001`.
