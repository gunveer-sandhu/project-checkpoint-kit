# Recovery and coordination

## Fresh session

Read the entry point, current state, relevant work rows, and handoff. Reconcile the checkpoint against the latest record and evidence. Load the matching procedure only. Resume actionable unfinished work within the user's current priority; do not restart completed research without a reason.

A good checkpoint identifies the last confirmed result, exact remaining scope, output paths, next action, blocker or pending outcome, and any freshness-dependent checks.

## Unknown external outcome

Suppose a request was attempted and the tool timed out. Record the target, action, time, any returned operation ID, and lack of confirmation. Inspect the destination or receipt before replaying. If the outcome remains unknown, hold that action and continue independent work. The workflow reduces accidental duplicate attempts; it cannot promise exactly-once effects.

Retain the difference between draft, queued, attempted, applied, and independently verified. An internal queue entry is not evidence that an external action happened.

## Multiple agents

Use one coordinator to update shared canonical state by default. Delegate disjoint task scopes and separate output paths. Workers return work IDs, evidence, exact checkpoints, and unresolved questions. The coordinator reconciles and records them.

If multiple writers are necessary, use actual backend version/conflict controls. A local owner field, a reservation timestamp, or a reread is only a coordination convention. Do not describe it as a distributed lock. Expired ownership does not prove an external action was never attempted.

Resolve collisions before overlapping side effects. Continue safe independent partitions when another partition is blocked. Never convert a few completed partitions into completion of their parent.

## Conflicting or stale context

Identify the precise conflict and the action it affects. Recheck the authoritative source where possible. Preserve both the old observation and the new evidence, then update the current record. Record policy changes with their authority; do not rewrite history to imply that new instructions were always in effect.

If the latest handoff conflicts with a current work row, inspect timestamps and evidence rather than blindly obeying either text. A handoff is a pointer, not a policy source.
