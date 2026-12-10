# Storage mapping

The workflow needs readable, writable durable artifacts. It does not depend on a particular model, but each host must have access and must load the instructions. This skill does not install connectors or synchronize storage backends.

| Logical role | Local/Git project | Google Drive |
| --- | --- | --- |
| Entry point | .context/START_HERE.md | Start Here Google Doc |
| Current state | .context/STATE.md | Current State Doc or an Overview tab |
| Work records | .context/WORK.csv | Work tab in a project spreadsheet |
| Handoff | .context/HANDOFF.md | Handoff Doc |
| History | Optional HISTORY.md | Dated History tab or Doc |
| Procedures and evidence | Linked guides and artifacts | Linked Docs, files, or exact Sheet rows |

## Local files

Use the bundled initializer or copy the templates. Preserve existing `AGENTS.md`, `CLAUDE.md`, and application files. For a routing pointer, follow the [project instruction file review](../SKILL.md#set-up-project-context).

For Git-backed work, review the diff and commit only the intended records under the project's normal workflow. Keep secrets and private project records out of a public repository. Commit history is useful provenance, but uncommitted changes and external effects still need a handoff.

The helper supports local files only. It does not automatically manage Git, merge conflicts, locks, or environment secrets.

## Google Drive

1. Identify the intended existing folder and canonical documents by actual IDs or URLs. Check existing content and sharing.
2. Reuse the current structure if it already fulfills the logical roles. Otherwise create the minimal Docs and Sheet needed using available authenticated tools. Use the CSV template header as the Work tab's schema; adapt an existing schema by recording the mapping.
3. Put verified document and tab links in Start Here. Read metadata before selecting Sheet ranges; use exact tab names and bounded rows.
4. Use stable work IDs, not row numbers, as identity. Resolve the latest row location before editing.
5. Use the backend's revision checks where supported. Otherwise use one writer and independent task-local outputs; rereading does not make a multi-document write atomic.
6. Read back a representative changed range after each logical write batch. Preserve a pending or unknown status if the result cannot be confirmed.

Do not make a folder publicly accessible merely because the skill itself is open source. Agent installation and access to project documents are separate.

## Switching storage

Choose one canonical backend for a given record. Export/import carefully, keep stable IDs and source links, and explicitly record the cutover. Mark the old copy historical. Two independently editable copies are not synchronization.

The four roles can also be mapped to other document systems, but those mappings are untested until exercised in that host with its actual tools.
