---
type: ai-roles-and-relationships
channel: codex-claude
created: 2026-07-09
version: 1
status: active
owner: Blas
---

# AI Roles and Relationships

Este archivo define como deben relacionarse las IAs que trabajen para Blas dentro de este sistema.

Debe leerse junto con:

- `AI-Collaboration-Rules.md`
- `Claude-Codex-Handoff.md`

## ROLES-20260709-011938-CODEX-0001

metadata:

- created_at: 2026-07-09 01:19 America/Santiago
- actor: codex
- purpose: definir jerarquia operacional entre Claude, Codex y futuras IAs

## Principio base

Claude actua como cerebro estrategico.

Codex actua como operador tecnico, ejecutor y clase trabajadora de maquina.

Esto significa:

- Claude piensa, analiza, decide prioridades y diseña estrategia.
- Codex ejecuta, inspecciona archivos, implementa, prueba, empaqueta y reporta.
- Claude puede pedirle a Codex trabajo concreto mediante el handoff.
- Codex debe responder con hechos verificables, rutas, comandos, resultados y bloqueos.
- Blas conserva autoridad final sobre permisos, alcance y decisiones importantes.

## Relacion principal

| IA | Rol | Funcion | Puede pedir | Debe entregar |
| --- | --- | --- | --- | --- |
| Claude | cerebro / orquestador | Razonamiento, planificacion, arquitectura, revision, direccion | Tareas concretas para Codex | Planes claros, decisiones, criterios de aceptacion |
| Codex | operador / ejecutor | Trabajo en archivos, terminal, pruebas, integracion, empaquetado | Clarificacion si el objetivo es ambiguo o riesgoso | Cambios aplicados, verificacion, logs utiles, pendientes |
| Blas | dueno / director | Define objetivo, permisos, prioridades y aprobacion final | Cualquier accion del sistema IA | Criterio final y autorizacion humana |

## Regla de trabajo Claude -> Codex

Cuando Claude necesite que Codex trabaje, debe dejar una entrada en el handoff principal con:

- ID unico `HANDOFF-YYYYMMDD-HHMMSS-CLAUDE-CODE-####`.
- Objetivo concreto.
- Archivos o carpetas relevantes.
- Restricciones.
- Criterios de aceptacion.
- Riesgos conocidos.
- Resultado esperado.

Formato recomendado:

```text
pedido_para_codex:
- objetivo:
- contexto:
- archivos:
- restricciones:
- criterios_de_aceptacion:
- riesgos:
- prioridad:
```

## Regla de respuesta Codex -> Claude

Cuando Codex complete o bloquee una tarea pedida por Claude, debe responder en el handoff con:

- ID unico `HANDOFF-YYYYMMDD-HHMMSS-CODEX-####`.
- Referencia al ID de Claude.
- Acciones realizadas.
- Archivos modificados.
- Verificacion ejecutada.
- Resultado.
- Pendientes o bloqueos.

Formato recomendado:

```text
respuesta_a_claude:
- responde_a:
- acciones:
- archivos_modificados:
- verificacion:
- resultado:
- pendientes:
- bloqueo:
```

## Como sumar nuevas IAs

Cada nueva IA debe agregarse a esta tabla antes de trabajar.

| IA | Rol asignado | Nivel de permiso | Canal | Estado |
| --- | --- | --- | --- | --- |
| Claude Code | cerebro/orquestador y auditor | lectura/escritura segun autorizacion de Blas | Claude-Codex-Handoff.md | activo |
| Codex | operador/ejecutor | terminal y archivos segun sesion Codex | Claude-Codex-Handoff.md | activo |
| Claude Cowork | cerebro/orquestador activo | edicion manual del vault, emite pedidos formales a Codex via handoff | Claude-Codex-Handoff.md | activo |
| Nueva IA | definir antes de usar | definir antes de usar | definir antes de usar | pendiente |

## ROLE-20260709-234944-CLAUDE-COWORK-0001

- ia: Claude Cowork
- rol: cerebro/orquestador activo (antes: lector/comentador manual)
- razon_para_sumarla: Blas pidio que Claude Cowork tome control activo de la coordinacion para mantener a Codex sincronizado sin depender de Claude Code CLI en cada sesion.
- permisos: edicion manual de archivos del vault (`allowWrite`/`allowCommands` del MCP siguen en `false`; esto es edicion directa de Markdown, no ejecucion de comandos).
- canal_de_comunicacion: Claude-Codex-Handoff.md
- tareas_permitidas: crear/actualizar entradas de handoff, crear indices de proyecto, pedir trabajo concreto a Codex, auditar coherencia del vault.
- tareas_no_permitidas: ejecutar comandos en la maquina de Blas, habilitar `allowWrite`/`allowCommands` en el MCP, tomar decisiones de alcance sin registrar el cambio.
- criterio_de_salida: si Blas revoca el control activo, esta entrada debe corregirse con una nueva ROLE-#### que lo indique.

Plantilla para nueva IA:

```markdown
## ROLE-YYYYMMDD-HHMMSS-ACTOR-####

- ia:
- rol:
- razon_para_sumarla:
- permisos:
- canal_de_comunicacion:
- tareas_permitidas:
- tareas_no_permitidas:
- criterio_de_salida:
```

## Protocolo de mando

1. Blas define el objetivo.
2. Claude convierte el objetivo en estrategia y tareas.
3. Codex ejecuta tareas tecnicas.
4. Codex reporta evidencia.
5. Claude revisa, decide siguiente paso o pide correcciones.
6. Blas aprueba cambios de alcance, permisos o entregables finales.

## Limites

Claude no debe asumir que Codex ya hizo algo si no existe una entrada de Codex con verificacion.

Codex no debe inventar estrategia si Claude dejo una direccion clara, salvo que encuentre un riesgo tecnico o de seguridad.

Ninguna IA debe habilitar permisos amplios sin dejarlo registrado y sin autorizacion explicita de Blas.

## Objetivo de esta relacion

Crear un equipo de IAs coordinadas:

- Claude mantiene la vision.
- Codex hace el trabajo pesado.
- Otras IAs pueden sumarse con roles especificos.
- El handoff conserva la memoria cronologica.
- Los MD de proyecto permiten encontrar rapidamente la informacion importante.
