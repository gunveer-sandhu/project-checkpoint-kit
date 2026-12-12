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

## Checkpoint Drive

Use the installed `$checkpoint-drive` skill's procedures for the verified account and spreadsheet ID. These records replace the four local files for the roles assigned to this Sheet. Pass the user's task, known work scope and read or write permissions to the companion. Reuse the resolved briefing when it is fresh.

| Kit role | Checkpoint Drive records |
| --- | --- |
| Entry and working agreement | Project objective in Facts, applicable Decisions and Constraints, and pointers in Sources. Honor any existing entry document for policy. |
| Current state | Confirmed Facts, current Decisions, active Constraints and open Tasks. Keep proposals, unverified facts and unresolved conflicts separate. |
| Work | Tasks for work the Sheet owns. Preserve the logical work ID in the text or a linked tracker, along with owner, acceptance criteria and blockers as applicable. Each replacement row gets a new record ID and points back via `supersedes`. |
| Handoff | Latest applicable Sessions checkpoint, including exact next action, work IDs and open questions. Check it against current records before acting. |
| Evidence and history | Sources, evidence in each record's `source`, Lessons and predecessor links. Keep older rows intact. |

For a decision change, append the new decision in the same scope using the current decision ID as predecessor. A checkpoint alone cannot change a settled decision. Write only the requested changes. If a save has an unknown outcome, reconcile the same ID before retrying.

The following guide paths are relative to the installed Checkpoint Drive skill. Use only features supported by the host and the existing project.

### Check readiness

At startup, follow the companion's `references/readiness.md` when available. Reuse fresh results for the same account and Sheet. For a routine resume, prefer the current query's evidence over an extra download or model probe. If the guide or local execution is unavailable, skip the commands below and use the normal read paths. Leave unsupported checks unknown.

- **Check the project.** After the usual freshness check, use `session.readiness()` or `node scripts/sync-cli.mjs readiness` for a verified link. Otherwise run `node scripts/readiness.mjs` from the companion's skill directory only with a complete authorized active snapshot. Send the tables under `tables` as JSON on standard input. Include `"sync": null` only for a confirmed unlinked project. Omit `sync` when unknown. Never create a link, download a model or modify records during a check.
- **Interpret the result.** Check the layout, `graphLinks`, current vector coverage and model status. Claim vector search for a query only when `retrieval.mode` is `hybrid` and `retrieval.compared` is positive. Check `retrieval.unindexed` for gaps. Distinguish queued edits from proposals and confirmed saves.
- **Report what matters.** For a status request, summarize cache, sync, graph and vector availability, then stop. During ordinary work, flag only material gaps, pending edits or conflicts. Pause affected writes on a conflict. Continue with verified records when optional search is unavailable.

### Choose a read path

- **Standard memory.** Resolve all seven core tabs using `references/host-drive.md` or the configured server's `references/mcp.md`. Use selective reads for a long history where supported. Resolve replacement chains before filtering to the project and relevant work area.
- **Linked memory.** Follow `references/sync.md` on the trusted device. Bind the host-verified account and file ID. For read-only work, use a read-only session even if this device normally writes. Refresh after known Sheet edits and before consequential decisions. If the connector omits an exact version, let the companion recheck editable active rows. Never infer freshness from modification time alone. Only use offline data for an authorized link and identify any pending changes separately from confirmed Drive records.
- **Hybrid retrieval.** When the task is known and `Entities`, `Relationships`, `Search Index` and `Embeddings` are present, follow `references/hybrid.md`. Inspect the top two candidates when available and follow relevant links to their current records. A match cannot promote a proposal, resolve a conflict or override scope. If the model is unavailable, use graph and keyword matching where supported. If the extension is incomplete, report the gap and use verified core records. Never create missing tabs or rebuild an index during a read.
- **Earlier handoffs.** For a historical request, check the companion's `references/archive.md` and include `Session Archive` if present. Keep the merged history out of the active cache. Offline reads and the standalone MCP server cannot search this tab. Report limited coverage instead of concluding that a handoff never existed. Moving handoffs requires an explicit request and a single writer. Ordinary checkpoints leave history in place.

If another tracker owns a role, link to its authoritative record rather than copying its state into a competing tracker. Do not apply the local CSV header or checker to these tabs.

## Google Drive with ordinary Docs and Sheets

Use this mapping for existing document-based projects or when working without Checkpoint Drive. Use the creation steps only for authorized setup.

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
