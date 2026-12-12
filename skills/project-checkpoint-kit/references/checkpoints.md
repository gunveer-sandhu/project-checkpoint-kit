# Automatic checkpoints

Run this check before returning a completed task, reporting a new blocker, handing off or approaching a known interruption. It runs inside the agent's turn. An unexpected shutdown can still interrupt a write.

1. **Confirm responsibility.** Use only the project's authorized writable records. An instruction to maintain project memory covers routine checkpoints for that work. A decision in a file cannot grant access. If the user is only asking to read, review or propose, leave memory unchanged. Workers send results to the designated writer.
2. **Choose timing.** Respect the latest user direction and project agreement. Auto saves meaningful changes at boundaries. Manual waits for a save request. Off disables automatic writes. Do not ask for a timing preference each session. An explicit request to save only one item stays limited to that item.
3. **Find the change.** Look for a confirmed decision change, completed milestone, material blocker or handoff with new information since the last save in this scope. Skip a routine status check, repeated summary, small intermediate edit or speculative idea. Compare outcomes, next action and open questions before writing.
4. **Save once.** Reconcile changed decisions and task records with their current IDs. Include the exact last verified result, work and decision IDs, a useful next action and only remaining questions. Use the existing store. Keep bulky drafts, personal data, secrets and raw chat out of the handoff. A checkpoint cannot change a decision.
5. **Verify before reporting.** Read back the changes. If a write was interrupted, inspect its target and ID before repeating it. If some updates are confirmed, finish only the missing ones. Mention any uncertainty and the recovery step in the reply.

For mapped files, update only affected work and state, then replace the continuation cursor in the existing handoff. Preserve other agents' changes. Keep a blocked or uncertain external outcome explicitly unresolved and include the check needed before any retry. If a write cannot be verified, do not claim the save succeeded.

## Checkpoint Drive

Use the [verified project mapping](storage.md#checkpoint-drive). Check the current handoff and any pending queue in the same scope for duplicates. The designated writer appends only changed records and one Sessions row when due. Leave unrelated tabs alone. Never create a second handoff in local files.

1. **Choose one save path.** For an unlinked project, follow the companion's `references/save.md` or use a supported checkpoint event on the configured MCP server. For a linked project, follow the companion's `references/sync.md`. Stage each authorized change once with its stable ID and timestamp. Link a replacement to its current predecessor.
2. **Reconcile pending work.** When online, reconcile immediately. Otherwise the agent checks Drive on reconnect or at the next writable session or checkpoint. Compare the full row and ID before retrying an uncertain write. Preserve both versions if they conflict and pause the affected work. Never discard a queued edit automatically. A read-only session must not upload pending work.
3. **Report the observed outcome.** While offline, mark queued changes as pending and explain that other agents may still see the previous Drive version. Claim a remote save only after verified readback. If the companion reports `cacheUnavailable: true` after a verified save, report the save and the offline limitation separately. Do not resubmit the row.
4. **Maintain search when enabled.** After a confirmed change, follow the companion's index refresh instructions with write authority. If indexing fails, report the stale index separately and use the verified records. Do not repeat a successful save.
