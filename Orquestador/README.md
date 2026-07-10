---
type: orquestador-readme
created: 2026-07-10
status: active
---

# Orquestador Claude + Codex

Script (`orchestrator.py`) que automatiza el ciclo ya definido en
[[AI-Roles-and-Relationships]]:

1. **Claude planifica** (cerebro): convierte un objetivo en una instruccion
   tecnica concreta, con archivos relevantes, restricciones, riesgos y
   criterios de aceptacion.
2. **Codex ejecuta** (operador): corre `codex exec --json` de forma no
   interactiva sobre esa instruccion, dentro de un repo y un sandbox
   explicitos.
3. **Claude audita** (opcional): revisa la salida de Codex y decide un
   veredicto (`aceptado` / `requiere_correccion` / `riesgo`).
4. **Se registra solo**: agrega una entrada `HANDOFF-...` a
   [[Claude-Codex-Handoff]] siguiendo
   [[Obsidian-Graph-Style-Protocol]] (metadata, callouts, wikilinks, tags),
   crea el nodo clickeable en `Handoffs/` y actualiza el indice cronologico.

No reemplaza el canal manual del vault: lo alimenta automaticamente, para que
Claude (en Cowork o Code) no tenga que copiar/pegar cada entrada a mano.

## Requisitos

- Python 3.10+.
- `pip install anthropic --break-system-packages` (solo si usaras el modo API,
  ver abajo).
- En Windows, si `zoneinfo` no encuentra `America/Santiago`: `pip install tzdata`.
- [Codex CLI](https://developers.openai.com/codex/cli) instalado, autenticado
  y con `codex` resolviendo en el PATH de la terminal donde corras el script
  (mismo requisito que ya se verifico para `claude` en
  `HANDOFF-20260709-014500-CLAUDE-CODE-0005`).
- El repo/carpeta donde Codex va a trabajar debe ser un repositorio Git
  (Codex lo exige salvo que se use `--skip-git-repo-check`, no expuesto aqui
  a proposito para mantener la protecion por defecto).

## Configuracion

Copia `config.example.json` a `orquestador.config.json` (mismo directorio) y
ajusta las rutas:

```json
{
  "vault_path": "C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp",
  "repo_path": "C:/ruta/al/repo/donde/Codex/va/a/trabajar",
  "claude_model_planner": "claude-sonnet-5",
  "claude_model_reviewer": "claude-sonnet-5",
  "sandbox": "read-only",
  "actor": "claude-cowork",
  "proyecto": "Proyectos/20260710-1530-orquestador-claude-codex",
  "allow_write": false,
  "allow_commands": false
}
```

`orquestador.config.json` no se versiona (contiene rutas locales) — mantenlo
fuera de cualquier repo publico si alguna vez este vault se sincroniza a uno.

## Modos de planificacion

### Modo API (automatico)

Requiere `ANTHROPIC_API_KEY` en el entorno. El script llama directamente a
`client.messages.create(...)` con el modelo configurado.

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
python orchestrator.py "Revisar el modulo de autenticacion y listar riesgos de seguridad"
```

### Modo manual (sin API key)

Si no quieres pagar llamadas de API, o solo tienes acceso a Claude via
Cowork/Code, usa `--manual-plan`: el script imprime el prompt exacto para que
lo pegues en una sesion de Claude, y luego pegas la respuesta JSON de vuelta
en la terminal.

```powershell
python orchestrator.py --manual-plan "Revisar el modulo de autenticacion y listar riesgos de seguridad"
```

## Seguridad (coherente con Regla 5 de AI-Collaboration-Rules.md)

- Por defecto Codex corre en sandbox `read-only`: puede leer e inspeccionar,
  no puede escribir ni ejecutar comandos con efecto.
- Para permitir escritura dentro del repo: `--allow-write` (usa
  `--sandbox workspace-write` internamente). Nunca se expone
  `danger-full-access` desde este script.
- `allow_commands` en la config queda documentado para coherencia con el
  resto del vault, pero este script no ejecuta comandos arbitrarios fuera de
  `codex exec`: la superficie de comandos la controla el propio sandbox de
  Codex.
- Usa `--dry-run` para ver exactamente que se escribiria en el vault (entrada
  completa + fila de indice) sin llamar a Codex ni a la API de Claude y sin
  tocar ningun archivo.

## Ejemplos

Vista previa sin tocar nada:

```powershell
python orchestrator.py --dry-run "Auditar seguridad del MCP claude-work-mcp"
```

Ejecucion real, con revision automatica, respondiendo a una entrada previa:

```powershell
python orchestrator.py `
  "Agregar tests unitarios para files.ts" `
  --responds-to HANDOFF-20260710-140358-CODEX-0012
```

Ejecucion real permitiendo que Codex escriba en el repo:

```powershell
python orchestrator.py --allow-write "Corregir el bug reportado en el issue #12"
```

## Limitaciones conocidas

- El parseo de eventos `item.completed` de `codex exec --json` cubre
  `agent_message`, `command_execution` y `file_change`; si Codex agrega tipos
  nuevos de item, el script simplemente los ignora (no rompe, pero tampoco
  los resume). Revisar `raw_events` en el resultado si hace falta mas
  detalle.
- El script asume que `## Indice cronologico` y su tabla existen tal como
  estan hoy en `Claude-Codex-Handoff.md`. Si esa seccion se reestructura a
  mano, revisar `insert_index_row()`.
- No crea ni actualiza el MD de proyecto en `Proyectos/` automaticamente; eso
  sigue siendo manual (Regla 3), salvo que se pida como mejora futura.
