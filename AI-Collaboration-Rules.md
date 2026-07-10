---
type: ai-collaboration-rules
channel: codex-claude
created: 2026-07-09
version: 1
status: active
owner: Blas
---

# AI Collaboration Rules

Este archivo define las reglas que Codex y Claude deben leer y respetar antes de trabajar juntos en este vault.

Archivo handoff principal:

`C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp/Claude-Codex-Handoff.md`

Archivo de roles y relaciones:

`C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp/AI-Roles-and-Relationships.md`

Carpeta para proyectos:

`C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp/Proyectos`

## RULES-20260709-011545-CODEX-0001

metadata:

- created_at: 2026-07-09 01:15 America/Santiago
- actor: codex
- purpose: reglas base para coordinacion entre IA

## Regla 1: marcas obligatorias por mensaje

Cada mensaje relevante entre Codex y Claude debe tener una marca unica.

Formato obligatorio para el handoff principal:

`HANDOFF-YYYYMMDD-HHMMSS-ACTOR-####`

Ejemplos:

- `HANDOFF-20260709-011545-CODEX-0003`
- `HANDOFF-20260709-012100-CLAUDE-CODE-0003`

Formato recomendado para cambios dentro de un proyecto:

`PROJECT-YYYYMMDD-HHMMSS-ACTOR-####`

Cada entrada debe incluir:

- ID unico.
- Fecha y hora local.
- Actor.
- Resumen breve.
- Enlaces o rutas tocadas.
- Resultado o siguiente paso.

Nunca borrar entradas anteriores. Si hay que corregir una entrada, agregar una nueva entrada que diga que corrige a la anterior.

## Regla 2: comunicacion optima entre IA

Codex y Claude deben escribir pensando que estan hablando con otra IA.

Usar comunicacion compacta, estructurada y operativa:

- Separar hechos, inferencias, riesgos y proximas acciones.
- Incluir rutas exactas cuando se hable de archivos.
- Incluir comandos exactos cuando se hable de ejecucion.
- Incluir errores exactos si algo falla.
- Evitar explicaciones largas si no agregan decision tecnica.
- Mantener suficiente contexto para que la otra IA pueda continuar sin pedir recapitulacion.

Formato recomendado:

```text
estado:
- hecho:
- inferencia:
- riesgo:
- accion_siguiente:
- bloqueo:
```

Si una IA hace cambios, debe dejar claro:

- Que cambio.
- Donde lo cambio.
- Como lo verifico.
- Que queda pendiente.

## Regla 3: cada proyecto nuevo debe tener su propio MD indice

Cuando se inicie un proyecto nuevo, crear una nota en:

`Proyectos/`

Nombre de archivo recomendado:

`YYYYMMDD-HHMM-nombre-breve.md`

Ejemplos:

- `20260709-0115-mcp-claude-workhub.md`
- `20260710-0930-tienda-riman-chile.md`

Ese MD de proyecto debe funcionar como indice para buscar informacion en el handoff principal.

Debe incluir:

- Objetivo del proyecto.
- Hora de inicio.
- Participantes IA.
- Ruta del trabajo.
- Links a entradas relevantes del handoff principal.
- Registro resumido de cambios.
- Estado actual.
- Proximo paso.

Plantilla minima:

```markdown
---
type: ai-project-index
project_id: PROJECT-YYYYMMDD-HHMM-NOMBRE
created: YYYY-MM-DD HH:mm America/Santiago
status: active
---

# Nombre breve del proyecto

## Objetivo

## Contexto

## Handoff principal

| ID | Resumen | Archivo/ruta |
| --- | --- | --- |

## Cambios

| ID | Hora local | Actor | Cambio breve | Verificacion |
| --- | --- | --- | --- | --- |

## Estado actual

## Proximo paso
```

## Regla 4: indice primero, detalle despues

El handoff principal puede crecer mucho. Por eso:

- El handoff principal guarda la cronologia completa.
- Cada MD de proyecto guarda un indice resumido.
- Las entradas del proyecto deben apuntar a IDs exactos del handoff.
- Si un proyecto se vuelve grande, el MD del proyecto puede crear subindices, pero debe conservar el archivo principal como punto de entrada.

## Regla 5: seguridad y permisos

Antes de habilitar permisos de escritura, comandos o APIs:

- Registrar el cambio en el handoff.
- Indicar por que se necesita.
- Indicar el alcance.
- Indicar como revertirlo.
- Verificar que no abre acceso innecesario al sistema.

Por defecto:

- `allowWrite=false`
- `allowCommands=false`
- `httpEndpoints=[]`

## Regla 6: cierre de turno

Cada IA, al terminar una accion relevante, debe dejar una entrada con:

- Resultado.
- Verificacion.
- Pendientes.
- ID de la entrada anterior a la que responde.

Esto permite que la otra IA retome el trabajo sin perder contexto.

## Regla 7: respetar roles

Antes de coordinar trabajo entre varias IAs, leer `AI-Roles-and-Relationships.md`.

La relacion base es:

- Claude: cerebro, orquestador, estratega y auditor.
- Codex: operador tecnico, ejecutor y clase trabajadora de maquina.
- Blas: dueno del objetivo, permisos y decisiones finales.

Si se suma una nueva IA, primero debe registrarse su rol, permisos, canal y responsabilidades en `AI-Roles-and-Relationships.md`.

## Regla 8: estilo Obsidian y grafo vivo

Antes de escribir nuevas entradas en `Claude-Codex-Handoff.md`, leer:

`C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp/Obsidian-Graph-Style-Protocol.md`

Cada entrada nueva debe estar formateada para verse bien en Obsidian y para crear nodos en Graph View.

Obligatorio:

- Usar `[[wikilinks]]` hacia actores, proyectos, conceptos, estados y protocolos.
- Usar tags tipo `#ai/handoff`, `#actor/codex`, `#actor/claude-code`, `#estado/listo`.
- Usar callouts de Obsidian cuando ayuden a leer rapido: `> [!summary]`, `> [!todo]`, `> [!warning]`, `> [!success]`.
- Crear o enlazar un nodo clickeable en `Handoffs/` con actor, hora e ID en el nombre.
- Conectar cada entrada con su proyecto, por ejemplo `[[Proyectos/20260709-0115-mcp-claude-workhub]]`.
- Conectar cada entrada con el actor, por ejemplo `[[Atlas/Actores/Codex]]` o `[[Atlas/Actores/Claude Code]]`.
- Conectar cada entrada con al menos un concepto, por ejemplo `[[Atlas/Conceptos/MCP]]`, `[[Atlas/Conceptos/Handoff]]` o `[[Atlas/Conceptos/Obsidian Graph]]`.

Objetivo:

- Que el handoff sea una bitacora tecnica.
- Que el grafo de Obsidian se vea como una red viva, futurista y navegable.
- Que Blas pueda entrar al vault y entender visualmente quien hizo que, en que proyecto, con que estado y hacia donde sigue.
- Que cada punto clickeable del grafo diga quien emitio el handoff, cuando lo emitio y cual es su ID.
