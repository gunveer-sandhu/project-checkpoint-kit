# Project Checkpoint Kit

Project Checkpoint Kit is an open-source Agent Skill for **AI project memory, task coordination, and handoffs across chats**. Give a fresh Codex chat the project goal, completed work, supporting evidence, and the exact next action. When agents work in parallel, each can see who owns a task and where to save its result.

- **Resume a project in a new chat** using saved decisions, work status, and the latest handoff.
- **Coordinate agent teams** using stable task IDs, named owners, and evidence-backed results.
- **Recover interrupted work** by checking blocked tasks and unconfirmed outcomes before retrying.

**v0.5.0 is a Codex-tested preview.** The [skill instructions](skills/project-checkpoint-kit/SKILL.md) follow the [Agent Skills specification](https://agentskills.io/specification). The [validation record](docs/VALIDATION.md) describes the setup, resumption, and installation checks.

## Install the preview

From your project directory, install the tagged release for Codex.

```bash
npx skills add gunveer-sandhu/project-checkpoint-kit@v0.5.0 --skill project-checkpoint-kit -a codex --copy
```

[Release notes and installation checks](https://github.com/gunveer-sandhu/project-checkpoint-kit/releases/tag/v0.5.0)

In Codex, start with this prompt.

```text
$project-checkpoint-kit Set up durable context for this project using the existing files. Then continue the next authorized task.
```

For file-based setup, use the [four starter files and save and resume prompts](#start-with-the-files). See the [recorded multi-agent demo](#coordinate-an-agent-team) for a worked example.

## Resume by name with Google Drive

If you already have [Checkpoint Drive](https://github.com/gunveer-sandhu/checkpoint-drive) installed and Google Drive connected, try this in a fresh chat with a project that has a memory Sheet.

> Let's continue Project Atlas.

When the kit runs, it checks the project's existing storage choice. For a named project without a known location, it asks Checkpoint Drive to find `PCK Memory — Atlas`. One matching Sheet supplies the current decisions, work and handoff. The agent follows explicit replacement links to find the active decision and leaves proposals open.

The kit reads the memory before acting. If two Sheets match, the agent asks which one to use. A lookup never creates a Sheet or migrates older Docs. Local projects and existing trackers keep their current workflow.

To add just the optional companion, follow the [Checkpoint Drive installation instructions](https://github.com/gunveer-sandhu/checkpoint-drive/tree/v0.5.0#install-in-codex). To install both published releases, paste this into Codex.

```text
Use $skill-installer to install both skills from these GitHub folders.
https://github.com/gunveer-sandhu/project-checkpoint-kit/tree/v0.5.0/skills/project-checkpoint-kit
https://github.com/gunveer-sandhu/checkpoint-drive/tree/v0.5.0/skills/checkpoint-drive
```

If the host misses a general continuation request, start with `$project-checkpoint-kit`. You can leave the storage choice to the kit.

For an authorized save, the kit uses the same Sheet and checks the written records by ID. See [how the seven tabs map to the kit](skills/project-checkpoint-kit/references/storage.md#checkpoint-drive).

### What changes in the v0.5.1 candidate

The installation commands above use the published kit v0.5.0. To try the updated instructions before release, point your agent at [this checkout’s skill](skills/project-checkpoint-kit/SKILL.md) with Checkpoint Drive v0.5.0 installed. Existing seven-tab Sheets need no migration.

- **Finding a decision.** When the project has the four optional search tabs, the agent uses graph links, keywords and local vector search when available. A close match never overrides a settled decision. Older handoffs are loaded only for history questions.
- **Working offline.** On a trusted device already linked to the Sheet, the agent can use a verified local copy and queue authorized edits. It checks Drive on reconnect or at the next writable session, then confirms each save by reading it back. Read-only requests leave the queue alone. Sync runs only while an agent is active.

See the [compatibility checks](docs/VALIDATION.md#checkpoint-drive-v050-compatibility) for what was tested.

## Keep the handoff current

When authorized to maintain a project's memory, the designated writer saves a checkpoint at a milestone, changed decision, blocker, handoff or expected interruption. Read-only requests and unchanged work leave memory alone. Manual and disabled timing are supported. Saves run as part of the agent's turn, so an unexpected shutdown can still interrupt one. See [when the kit saves](skills/project-checkpoint-kit/references/checkpoints.md).

To bring existing Docs into a memory, name the source documents and ask for a migration preview. Checkpoint Drive shows the proposed records and their sources before writing. After approval, it verifies each change and leaves the originals in place. Use the [migration guide](https://github.com/gunveer-sandhu/checkpoint-drive/blob/v0.5.0/skills/checkpoint-drive/references/migrate.md) for retries and conflicts.

For a larger project, give an exact work scope when you know it. The companion checks all replacement links, keeps project-wide decisions and can skip unrelated or historical row bodies. A [cross-client exercise](https://github.com/gunveer-sandhu/checkpoint-drive/blob/v0.5.0/docs/interoperability.md) uses fictional records to test continuity on a new host.

## Check project memory

> Is Atlas ready to use? Check the local cache, pending changes, graph links and vector search. Just report.

The kit in this checkout [checks readiness](skills/project-checkpoint-kit/references/storage.md#check-readiness) when it resumes a verified memory. With a compatible Checkpoint Drive installation, the agent can tell whether it found a working model, how many records have current vectors and whether a search actually used them. Older versions still support ordinary resumes. The agent leaves any unverified details open.

Checking readiness never enables sync, installs a model, changes the Sheet or uploads queued edits.

## What local setup creates

Four files under your project's `.context/` directory:

| File | Purpose |
| --- | --- |
| `START_HERE.md` | Objective, standing constraints, authority, and routes to the right context |
| `STATE.md` | Compact current situation and material unknowns |
| `WORK.csv` | Stable task IDs, scope, ownership, status, next actions, and evidence |
| `HANDOFF.md` | Exact continuation point and anything that must be reconciled before resuming |

Add detailed guides, evidence artifacts, and history when they are useful. Existing documents can fulfill these roles: the skill asks agents to map what already exists before creating another system. The [context model](skills/project-checkpoint-kit/references/context-model.md) defines the fields and responsibilities.

## Coordinate an agent team

1. The coordinator assigns each worker a task ID, a clear scope, and a separate output path in `WORK.csv`.
2. Workers read the shared project instructions, handle their own tasks, and save their results with evidence.
3. The coordinator verifies the results and updates the shared ledger, state, and handoff. A fresh chat can then see what’s complete, what remains open, and what to do next.

Use one coordinator to write the shared records. If several agents need to write the same record, use the storage system's conflict controls.

In the recorded demo, two worker chats ran in parallel and returned separate findings. A fresh coordinator verified their evidence and updated the shared records. [Agent team demo](docs/evaluations/agent-team-demo.md)

## Start with the files

Copy the four [starter files](skills/project-checkpoint-kit/assets/templates/) into a `.context/` folder inside your project. Replace `{{PROJECT_NAME}}` with the project name and `{{UTC_NOW}}` with the current UTC time. Record your goal and standing constraints in `START_HERE.md` and the first concrete action in `HANDOFF.md`. You can also use existing documents for the same roles.

Give the chat access to the project records and the relevant evidence. In a chat that returns text, ask for the updated file contents and save them in `.context/` before opening a fresh chat.

**Save progress before you stop**

> Update `.context/STATE.md` with what is confirmed and what remains open. Update `.context/WORK.csv` with task status and evidence, preserving the task IDs. Write the exact next action in `.context/HANDOFF.md`. If an earlier action has an unknown outcome, record what to check before retrying it.

**Resume in a fresh chat**

> Read `START_HERE.md`, `STATE.md`, the relevant rows in `WORK.csv`, and `HANDOFF.md` in `.context/`. Check the handoff against the current records and evidence. Continue the next authorized unfinished task, then update the project records.

## Try it locally

You need an agent that can read the skill and your project files. The helper needs **Python 3.10+** and uses the standard library. Use `python` in place of `python3` if that is your Python 3 command. Substitute your own absolute paths below and use an existing project directory.

From this repository's root:

```bash
python3 skills/project-checkpoint-kit/scripts/context.py init "/absolute/path/to/my-project" --name "My project"
python3 skills/project-checkpoint-kit/scripts/context.py check "/absolute/path/to/my-project/.context"
```

The initializer refuses an existing `.context` destination. It creates a scaffold, which still needs an actual objective, constraints, and next action. A successful structural check does not establish that setup is meaningful or that any work is complete.

To install the skill from this local checkout, run the following **from the target project directory**:

```bash
npx skills add "/absolute/path/to/project-checkpoint-kit" --skill project-checkpoint-kit -a codex --copy
```

Use `-a claude-code` for Claude Code. The optional [Skills CLI](https://github.com/vercel-labs/skills) currently requires Node.js 22.20+; it installs to the current project by default.

Without the CLI, copy the complete `skills/project-checkpoint-kit/` directory into one of these host locations. Preserve its references, templates, and scripts, and check for an existing installation before copying.

| Host | Project installation | Personal installation |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/project-checkpoint-kit/` | `~/.agents/skills/project-checkpoint-kit/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/project-checkpoint-kit/` | `~/.claude/skills/project-checkpoint-kit/` |

After a project-local Codex installation, you can initialize directly from the installed skill, while in the target project's root:

```bash
python3 .agents/skills/project-checkpoint-kit/scripts/context.py init . --name "My project"
python3 .agents/skills/project-checkpoint-kit/scripts/context.py check .context --json
```

For a Claude Code installation, use `.claude/skills/project-checkpoint-kit/scripts/context.py` instead. If you already initialized the context, skip `init` and continue with the existing files.

When the storage location is open during first-time setup, the agent asks where to keep the records. It offers the applicable choices, such as existing project records, a local `.context/` folder, or a shared folder.

The agent uses the project brief to fill in the goal, what counts as done, and the first action, asking about any gaps. You can also say who will pick up the handoff, when to save checkpoints, and whether a fresh chat should show you its next action and wait for review.

In Claude Code, use `/project-checkpoint-kit` with the same request. A later session can start with:

```text
Use Project Checkpoint Kit to resume this project. Read .context/START_HERE.md, reconcile the current work and handoff, and continue the next actionable task.
```

Installing a skill makes the workflow available. It does not make the agent read project context on every turn. A short pointer in the project's `AGENTS.md` or `CLAUDE.md` can route future sessions. The skill previews the exact edit and waits for approval before writing it.

## The working loop

1. **Orient:** read the entry point, relevant current state, work rows, and handoff.
2. **Reconcile:** resolve stale or conflicting records and any unconfirmed external outcome.
3. **Execute:** perform authorized work with explicit scope and ownership.
4. **Checkpoint:** save evidence, exact remaining work, and the next action.
5. **Hand off:** leave a short continuation cursor that points to canonical records.

`done` means the task's stated scope has been satisfied and evidence recorded. A partial result remains unfinished. An external request that timed out has an unknown outcome until its destination or receipt is checked. These are workflow instructions, not guarantees enforced by a runtime.

## Local files and shared documents

The same roles can map to Google Docs and a project spreadsheet. The mapping uses the host's existing authenticated Drive tools and relies on one canonical location for each record. See the [storage mapping](skills/project-checkpoint-kit/references/storage.md).

Choose one canonical location for each record and give each participant access to the records they need.

## Examples and validation

- [Software project context](examples/software/)
- [Research project context](examples/research/)
- [Recorded Codex continuation demo](docs/evaluations/codex-demo.md)
- [Validation scope and recorded results](docs/VALIDATION.md)
- [Distribution and release checklist](docs/DISTRIBUTION.md)

The [helper](skills/project-checkpoint-kit/scripts/context.py) checks required files and work-record structure, including duplicate IDs, allowed statuses, timestamps, and status-dependent fields. Evidence, link reachability, freshness, and task completion require separate checks. The [validation record](docs/VALIDATION.md) reports which hosts and scenarios were exercised.

## Scope

The skill provides a project convention for keeping context across sessions. Agents read the context, maintain the records, and verify consequential claims.

## Design review before coding

Pair Project Checkpoint Kit with [Tandem](https://github.com/gunveer-sandhu/tandem) when you want the agent to explain design tradeoffs and get your approval before implementing a plan. Project Checkpoint Kit carries those decisions, their evidence, and the next action into the next chat.

## License

[MIT](LICENSE)
