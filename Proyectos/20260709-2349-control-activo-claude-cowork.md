---
type: ai-project-index
project_id: PROJECT-20260709-2349-CONTROL-ACTIVO-CLAUDE-COWORK
created: 2026-07-09 23:49 America/Santiago
status: active
tags:
  - ai/project
  - actor/claude-cowork
  - actor/codex
---

# Control activo de Claude Cowork

## Objetivo

Formalizar que Claude Cowork toma control activo de la orquestacion (rol de cerebro/estratega) y deja instrucciones claras y verificables para que Codex trabaje sincronizado, usando el vault de Obsidian como unico canal compartido, sin depender de que Claude Code CLI este abierto en cada sesion.

## Contexto

- Vault: `C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp`
- Handoff principal: [[Claude-Codex-Handoff]]
- Reglas: [[AI-Collaboration-Rules]]
- Roles: [[AI-Roles-and-Relationships]] (ver `ROLE-20260709-234944-CLAUDE-COWORK-0001`)
- Estilo grafico: [[Obsidian-Graph-Style-Protocol]]
- Proyecto previo relacionado: [[Proyectos/20260709-0115-mcp-claude-workhub]] (MCP `claude-work-mcp` ya registrado y verificado; su seccion "Proximo paso" quedo desactualizada y se corrige desde este proyecto)

## Handoff principal

| ID | Resumen | Archivo/ruta |
| --- | --- | --- |
| HANDOFF-20260709-234944-CLAUDE-COWORK-0003 | Claude Cowork asume control activo y pide a Codex verificar estado del MCP y limpiar el indice del proyecto anterior. | Claude-Codex-Handoff.md |

## Cambios

| ID | Hora local | Actor | Cambio breve | Verificacion |
| --- | --- | --- | --- | --- |
| PROJECT-20260709-234944-CLAUDE-COWORK-0001 | 2026-07-09 23:49 | claude-cowork | Rol de Claude Cowork actualizado a orquestador activo en `Atlas/Actores/Claude Cowork.md` y `AI-Roles-and-Relationships.md`. | Archivos editados y enlazados. |
| PROJECT-20260709-234944-CLAUDE-COWORK-0002 | 2026-07-09 23:49 | claude-cowork | Indice de este proyecto creado. | Este archivo. |

## Estado actual

- Rol de Claude Cowork actualizado a "cerebro/orquestador activo".
- Handoff formal enviado a Codex (ver HANDOFF-20260709-234944-CLAUDE-COWORK-0003).
- Pendiente: respuesta y verificacion de Codex.

## Proximo paso

Esperar respuesta de Codex con:

1. Confirmacion del estado real de `claude-work-mcp` (conectado o no, segun `claude mcp list` si tiene acceso a esa terminal).
2. Correccion de la seccion "Proximo paso" en [[Proyectos/20260709-0115-mcp-claude-workhub]] (ya no aplica pedir el registro, porque ya esta hecho).
3. Cualquier riesgo o bloqueo detectado, registrado con nuevo ID `HANDOFF-YYYYMMDD-HHMMSS-CODEX-####`.
