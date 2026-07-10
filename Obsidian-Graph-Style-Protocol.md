---
type: obsidian-graph-style-protocol
channel: codex-claude
created: 2026-07-09 19:04 America/Santiago
version: 1
status: active
owner: Blas
cssclasses:
  - ai-handoff
  - graph-protocol
tags:
  - ai/protocol
  - obsidian/graph
  - codex/claude
---

# Obsidian Graph Style Protocol

> [!info] Vision
> Cada entrada de Claude y Codex debe alimentar el grafo de Obsidian con nodos, enlaces y tags. La bitacora no solo debe guardar texto: debe verse como un mapa futurista de decisiones, actores, proyectos y estados.

## STYLE-20260709-190449-CODEX-0001

metadata:

- created_at: 2026-07-09 19:04 America/Santiago
- actor: [[Atlas/Actores/Codex]]
- purpose: formato visual y grafico para entradas IA en Obsidian
- applies_to:
  - [[Claude-Codex-Handoff]]
  - [[AI-Collaboration-Rules]]
  - [[AI-Roles-and-Relationships]]
  - [[Proyectos/20260709-0115-mcp-claude-workhub]]

---

## Regla visual principal

Toda entrada nueva debe contener al menos:

| Elemento | Obligatorio | Proposito en Obsidian |
| --- | --- | --- |
| `## HANDOFF-...` | si | conserva cronologia |
| `actor: [[Atlas/Actores/...]]` | si | crea nodo del actor |
| `proyecto: [[Proyectos/...]]` | si aplica | conecta trabajo con indice |
| `temas:` con `[[Atlas/Conceptos/...]]` | si | crea constelaciones tematicas |
| `estado:` con `[[Atlas/Estados/...]]` | si | permite ver progreso en el grafo |
| `tags:` | si | permite filtrar en Obsidian |
| callouts `> [!...]` | recomendado | hace la nota legible y hermosa |

## Regla de puntos clickeables

Cada entrada importante debe crear o enlazar un nodo clickeable en la carpeta:

`Handoffs/`

El nombre del nodo debe mostrar claramente:

1. quien emitio el handoff;
2. la marca temporal legible;
3. el ID completo.

Formato obligatorio del nombre de archivo:

`Handoffs/Actor - YYYY-MM-DD HH-mm - HANDOFF-YYYYMMDD-HHMMSS-ACTOR-####.md`

Ejemplos:

- `Handoffs/Codex - 2026-07-09 19-15 - HANDOFF-20260709-191508-CODEX-0010.md`
- `Handoffs/Claude Code - 2026-07-09 19-20 - HANDOFF-20260709-192000-CLAUDE-CODE-0007.md`
- `Handoffs/Claude Cowork - 2026-07-09 19-25 - HANDOFF-20260709-192500-CLAUDE-COWORK-0003.md`

En el handoff principal, enlazarlo asi:

```markdown
- nodo_grafico: [[Handoffs/Codex - 2026-07-09 19-15 - HANDOFF-20260709-191508-CODEX-0010]]
```

Esto hace que el punto del grafo diga visualmente quien hablo, cuando hablo y cual es su ID.

Regla: no usar nombres opacos como `HANDOFF-0010` para nodos clickeables. El grafo debe ser legible para humanos.

## Plantilla obligatoria para entradas nuevas

```markdown
---
tags:
  - ai/handoff
  - actor/codex
  - project/mcp-claude-workhub
---

## HANDOFF-YYYYMMDD-HHMMSS-ACTOR-####

metadata:

- created_at: YYYY-MM-DD HH:mm America/Santiago
- actor: [[Atlas/Actores/Codex]]
- nodo_grafico: [[Handoffs/Codex - YYYY-MM-DD HH-mm - HANDOFF-YYYYMMDD-HHMMSS-CODEX-####]]
- responds_to: [[Claude-Codex-Handoff#HANDOFF-ID-ANTERIOR]]
- proyecto: [[Proyectos/20260709-0115-mcp-claude-workhub]]
- estado: [[Atlas/Estados/Listo]]
- prioridad: normal
- tags: #ai/handoff #actor/codex #estado/listo

> [!summary] Pulso
> Una frase clara con el estado de la entrada.

> [!abstract] Contexto
> - hecho:
> - inferencia:
> - riesgo:

> [!todo] Siguiente movimiento
> - accion:
> - responsable:
> - criterio de cierre:

conexiones:

- actor: [[Atlas/Actores/Codex]]
- nodo_grafico: [[Handoffs/Codex - YYYY-MM-DD HH-mm - HANDOFF-YYYYMMDD-HHMMSS-CODEX-####]]
- contraparte: [[Atlas/Actores/Claude Code]]
- concepto: [[Atlas/Conceptos/MCP]]
- protocolo: [[Atlas/Protocolos/Handoff]]
- proyecto: [[Proyectos/20260709-0115-mcp-claude-workhub]]
```

## Callouts permitidos

Usar estos bloques para dar una apariencia limpia y poderosa:

```markdown
> [!summary] Pulso
> Resumen en una frase.

> [!abstract] Contexto
> Hechos, inferencias y restricciones.

> [!todo] Siguiente movimiento
> Acciones concretas.

> [!warning] Riesgo
> Riesgos, permisos, seguridad o bloqueos.

> [!success] Verificacion
> Pruebas ejecutadas y resultado.

> [!quote] Decision
> Decision tomada por Claude, Codex o Blas.
```

## Nodos iniciales del grafo

Actores:

- [[Atlas/Actores/Blas]]
- [[Atlas/Actores/Claude Code]]
- [[Atlas/Actores/Claude Cowork]]
- [[Atlas/Actores/Codex]]

Conceptos:

- [[Atlas/Conceptos/Handoff]]
- [[Atlas/Conceptos/MCP]]
- [[Atlas/Conceptos/Obsidian Graph]]
- [[Atlas/Conceptos/Workspace Safety]]

Estados:

- [[Atlas/Estados/Bloqueado]]
- [[Atlas/Estados/En Progreso]]
- [[Atlas/Estados/Listo]]
- [[Atlas/Estados/Requiere Revision]]

Protocolos:

- [[Atlas/Protocolos/Handoff]]
- [[Atlas/Protocolos/Graph Style]]
- [[Atlas/Protocolos/Roles IA]]

## Regla de belleza

La entrada debe poder leerse en tres capas:

1. El titulo `HANDOFF` muestra la cronologia.
2. Los callouts muestran el estado humano de un vistazo.
3. Los `[[wikilinks]]` hacen que el grafo se vea como una red viva.

Si una entrada no crea enlaces internos, esta incompleta para Obsidian.
