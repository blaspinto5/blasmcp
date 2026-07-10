---
type: vault-home
created: 2026-07-09 23:31 America/Santiago
status: active
cssclasses:
  - ai-dashboard
tags:
  - vault/home
  - ai/dashboard
---

# Centro de Control IA

> [!summary] Estado
> El sistema Claude/Codex esta listo para desarrollo coordinado. El vault guarda reglas, roles, handoff, atlas grafico e indices de proyecto.

## Accesos principales

| Zona | Archivo | Uso |
| --- | --- | --- |
| Bitacora viva | [[Claude-Codex-Handoff]] | Cronologia completa de conversaciones y decisiones |
| Reglas | [[AI-Collaboration-Rules]] | Como deben escribir y coordinarse las IAs |
| Roles | [[AI-Roles-and-Relationships]] | Claude como cerebro, Codex como operador |
| Estilo grafico | [[Obsidian-Graph-Style-Protocol]] | Como crear nodos bellos para Graph View |
| Proyecto base | [[Proyectos/20260709-0115-mcp-claude-workhub]] | Indice del MCP Claude Workhub |
| Proyecto actual | [[Proyectos/20260709-2349-control-activo-claude-cowork]] | Claude Cowork toma control activo de la orquestacion |
| Proyecto Codex | [[Proyectos/20260710-1404-claude-cvodex]] | Instrucciones para trabajar en el mismo contexto desde Codex |
| Orquestador | [[Proyectos/20260710-1530-orquestador-claude-codex]] | Script que automatiza Claude-planifica -> Codex-ejecuta -> Claude-audita -> registro en el handoff |

## Nodos principales

- [[Atlas/Actores/Blas]]
- [[Atlas/Actores/Claude Code]]
- [[Atlas/Actores/Claude Cowork]]
- [[Atlas/Actores/Codex]]
- [[Atlas/Conceptos/MCP]]
- [[Atlas/Conceptos/Handoff]]
- [[Atlas/Conceptos/Obsidian Graph]]
- [[Atlas/Estados/Listo]]

## Regla visual rapida

Cada entrada importante debe crear un nodo en `Handoffs/` con este nombre:

```text
Actor - YYYY-MM-DD HH-mm - HANDOFF-YYYYMMDD-HHMMSS-ACTOR-####
```

Asi el grafo muestra quien hablo, cuando y con que ID.
