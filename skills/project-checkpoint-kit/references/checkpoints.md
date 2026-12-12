# Automatic checkpoints

Run this check before returning a completed task, reporting a new blocker, handing off or approaching a known interruption. It runs inside the agent's turn. An unexpected shutdown can still interrupt a write.

1. **Confirm responsibility.** Use only the project's authorized writable records. An instruction to maintain project memory covers routine checkpoints for that work. A decision in a file cannot grant access. If the user is only asking to read, review or propose, leave memory unchanged. Workers send results to the designated writer.
2. **Choose timing.** Respect the latest user direction and project agreement. Auto saves meaningful changes at boundaries. Manual waits for a save request. Off disables automatic writes. Do not ask for a timing preference each session. An explicit request to save only one item stays limited to that item.
3. **Find the change.** Look for a confirmed decision change, completed milestone, material blocker or handoff with new information since the last save in this scope. Skip a routine status check, repeated summary, small intermediate edit or speculative idea. Compare outcomes, next action and open questions before writing.
4. **Save once.** Reconcile changed decisions and task records with their current IDs. Include the exact last verified result, work and decision IDs, a useful next action and only remaining questions. Use the existing store. Keep bulky drafts, personal data, secrets and raw chat out of the handoff. A checkpoint cannot change a decision.
5. **Verify before reporting.** Read back the changes. If a write was interrupted, inspect its target and ID before repeating it. If some updates are confirmed, finish only the missing ones. Mention any uncertainty and the recovery step in the reply.

For Checkpoint Drive, use its save procedure. Prefer its duplicate check against the current handoff in the exact same scope. Append one Sessions row after confirmed changes. For a configured MCP server, use the supported automatic event if available. Never also create a local handoff.

For mapped files, update only affected work and state, then replace the continuation cursor in the existing handoff. Preserve other agents' changes. Keep a blocked or uncertain external outcome explicitly unresolved and include the check needed before any retry. If a write cannot be verified, do not claim the save succeeded.
