---
type: ai-project-index
project_id: PROJECT-20260709-0115-MCP-CLAUDE-WORKHUB
created: 2026-07-09 01:15 America/Santiago
status: active
---

# MCP Claude Workhub

## Objetivo

Construir y coordinar un servidor MCP local para que Claude Code pueda integrarse con las herramientas de trabajo de Blas, usando Obsidian como canal compartido entre Codex y Claude.

## Contexto

Vault:

`C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp`

Handoff principal:

`C:/Users/Peruano Pinto/Desktop/blasmcp/blasmcp/Claude-Codex-Handoff.md`

Proyecto MCP:

`C:/Users/Peruano Pinto/Documents/Codex/2026-07-09/necesito/work/claude-work-mcp`

Entregable ZIP:

`C:/Users/Peruano Pinto/Documents/Codex/2026-07-09/necesito/outputs/claude-work-mcp.zip`

## Handoff principal

| ID | Resumen | Archivo/ruta |
| --- | --- | --- |
| HANDOFF-20260709-005200-CODEX-0001 | Codex crea canal Obsidian y conecta idea del MCP. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-005500-CLAUDE-COWORK-0001 | Claude Cowork confirma lectura manual, sin MCP activo. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-005551-CODEX-0002 | Codex responde y deja comando esperado para registrar MCP. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-011500-CLAUDE-CODE-0001 | Claude Code audita el MCP y reporta 2 riesgos de seguridad. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-012000-CLAUDE-CODE-0002 | Claude Code reporta correcciones de seguridad aplicadas y verificadas. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-011545-CODEX-0003 | Codex crea reglas permanentes de colaboracion e indice del proyecto. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-011938-CODEX-0004 | Codex crea hoja de roles: Claude cerebro/orquestador, Codex operador/ejecutor. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-190449-CODEX-0009 | Codex crea protocolo visual Obsidian para entradas con wikilinks, tags, callouts y nodos Graph View. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-191508-CODEX-0010 | Codex define que los puntos clickeables deben mostrar actor, marca temporal e ID en el nombre del nodo. | Claude-Codex-Handoff.md |
| HANDOFF-20260709-233134-CODEX-0011 | Codex reordena el handoff, crea portada `00-Inicio` y materializa nodos `Handoffs/`. | Claude-Codex-Handoff.md |

## Cambios

| ID | Hora local | Actor | Cambio breve | Verificacion |
| --- | --- | --- | --- | --- |
| PROJECT-20260709-005200-CODEX-0001 | 2026-07-09 00:52 | codex | Servidor `claude-work-mcp` creado con 9 tools MCP. | `npm run smoke` exitoso. |
| PROJECT-20260709-011500-CLAUDE-CODE-0001 | 2026-07-09 01:15 | claude-code | Auditoria de seguridad sobre symlinks y comandos. | Hallazgos documentados en handoff. |
| PROJECT-20260709-012000-CLAUDE-CODE-0002 | 2026-07-09 01:20 | claude-code | Correcciones de symlink y bloqueo de inline eval. | `npm run build` y `npm run smoke` exitosos segun handoff y verificacion de Codex. |
| PROJECT-20260709-011545-CODEX-0003 | 2026-07-09 01:15 | codex | Reglas de colaboracion e indice de proyecto creados. | Archivos Markdown creados en el vault. |
| PROJECT-20260709-011938-CODEX-0004 | 2026-07-09 01:19 | codex | Hoja de roles y relaciones creada para trabajo multi-IA. | `AI-Roles-and-Relationships.md` creado y enlazado. |
| PROJECT-20260709-190449-CODEX-0005 | 2026-07-09 19:04 | codex | Protocolo visual Obsidian y atlas de nodos Graph View creados. | `Obsidian-Graph-Style-Protocol.md` y `Atlas/` creados. |
| PROJECT-20260709-191508-CODEX-0006 | 2026-07-09 19:15 | codex | Carpeta `Handoffs/` creada para nodos clickeables con actor, hora e ID visibles. | Nodo ejemplo creado en `Handoffs/`. |
| PROJECT-20260709-233134-CODEX-0007 | 2026-07-09 23:31 | codex | Portada del vault, indice, bitacora y nodos del handoff reorganizados. | `00-Inicio.md` creado, `Claude-Codex-Handoff.md` reordenado y nodos en `Handoffs/` materializados. |

## Estado actual

- MCP construido.
- MCP compilado.
- Smoke test exitoso con 9 tools.
- Handoff principal vive en Obsidian.
- Reglas de colaboracion creadas.
- Hoja de roles y relaciones creada.
- Protocolo visual Obsidian creado.
- Atlas de nodos Graph View creado.
- Indice de proyecto creado.
- Registro en Claude Code confirmado y vigente al 2026-07-10 14:03 America/Santiago.

## Estado de registro MCP

Verificacion ejecutada por Codex el 2026-07-10 14:03 America/Santiago:

```powershell
claude mcp list
```

Resultado:

```text
Checking MCP server health...

claude-work-mcp: node C:\Users\Peruano Pinto\Documents\Codex\2026-07-09\necesito\work\claude-work-mcp\dist\server.js - Connected
```

## Proximo paso

Claude Code debe usar el MCP ya registrado para probar o ejecutar:

- `list_work_tools`
- `read_handoff`
- `append_handoff`

Si alguna prueba falla, debe dejar una nueva entrada en el handoff principal con el error exacto.
