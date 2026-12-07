# Project Continuity Notes

**Portable project context. Recoverable work across agent sessions.**

An instruction-driven context layer for long-running projects: keep project policy, current state, work ownership, evidence, and the next action outside the conversation. Give the next agent a small set of artifacts it can read and continue from.

**v0.1.0 is a Codex-tested preview.** The validation record covers local setup, fresh-chat resumption, and the shared-storage mapping. [Validation record](docs/VALIDATION.md)

Use it for software development, research, operations, or any continuing project where a fresh session needs to know what is true, what has happened, and what remains. The core is a portable [Agent Skill](https://agentskills.io/specification). An optional Python helper initializes and checks local files; no hosted service is required.

## What it creates

Four files under your project's `.context/` directory:

| File | Purpose |
| --- | --- |
| `START_HERE.md` | Objective, standing constraints, authority, and routes to the right context |
| `STATE.md` | Compact current situation and material unknowns |
| `WORK.csv` | Stable task IDs, scope, ownership, status, next actions, and evidence |
| `HANDOFF.md` | Exact continuation point and anything that must be reconciled before resuming |

Add detailed guides, evidence artifacts, and history when they are useful. Existing documents can fulfill these roles: the skill asks agents to map what already exists before creating another system. The [context model](skills/project-continuity-notes/references/context-model.md) defines the fields and responsibilities.

## Install the preview

From your project directory, install the tagged release for Codex.

```bash
npx skills add gunveer-sandhu/project-continuity-notes@v0.1.0 --skill project-continuity-notes -a codex --copy
```

[Release notes and installation checks](https://github.com/gunveer-sandhu/project-continuity-notes/releases/tag/v0.1.0)

## Try it locally

You need an agent that can read the skill and your project files. The helper needs **Python 3.10+** and uses the standard library. Use `python` in place of `python3` if that is your Python 3 command. Substitute your own absolute paths below and use an existing project directory.

From this repository's root:

```bash
python3 skills/project-continuity-notes/scripts/context.py init "/absolute/path/to/my-project" --name "My project"
python3 skills/project-continuity-notes/scripts/context.py check "/absolute/path/to/my-project/.context"
```

The initializer refuses an existing `.context` destination. It creates a scaffold, which still needs an actual objective, constraints, and next action. A successful structural check does not establish that setup is meaningful or that any work is complete.

To install the skill from this local checkout, run the following **from the target project directory**:

```bash
npx skills add "/absolute/path/to/project-continuity-notes" --skill project-continuity-notes -a codex --copy
```

Use `-a claude-code` for Claude Code. The optional [Skills CLI](https://github.com/vercel-labs/skills) currently requires Node.js 22.20+; it installs to the current project by default.

Without the CLI, copy the complete `skills/project-continuity-notes/` directory into one of these host locations. Preserve its references, templates, and scripts, and check for an existing installation before copying.

| Host | Project installation | Personal installation |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/project-continuity-notes/` | `~/.agents/skills/project-continuity-notes/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/project-continuity-notes/` | `~/.claude/skills/project-continuity-notes/` |

After a project-local Codex installation, you can initialize directly from the installed skill, while in the target project's root:

```bash
python3 .agents/skills/project-continuity-notes/scripts/context.py init . --name "My project"
python3 .agents/skills/project-continuity-notes/scripts/context.py check .context --json
```

For a Claude Code installation, use `.claude/skills/project-continuity-notes/scripts/context.py` instead. If you already initialized the context, skip `init` and continue with the existing files.

Invoke the skill in Codex with:

```text
$project-continuity-notes Set up durable context for this project using the existing files. Then continue the next authorized task.
```

In Claude Code, use `/project-continuity-notes` with the same request. A later session can start with:

```text
Use Project Continuity Notes to resume this project. Read .context/START_HERE.md, reconcile the current work and handoff, and continue the next actionable task.
```

Installing a skill makes the workflow available. It does not make the agent read project context on every turn. An appropriate short pointer in the project's existing `AGENTS.md` or `CLAUDE.md` can route future sessions; preserve the instructions already there.

## The working loop

1. **Orient:** read the entry point, relevant current state, work rows, and handoff.
2. **Reconcile:** resolve stale or conflicting records and any unconfirmed external outcome.
3. **Execute:** perform authorized work with explicit scope and ownership.
4. **Checkpoint:** save evidence, exact remaining work, and the next action.
5. **Hand off:** leave a short continuation cursor that points to canonical records.

`done` means the task's stated scope has been satisfied and evidence recorded. A partial result remains unfinished. An external request that timed out has an unknown outcome until its destination or receipt is checked. These are workflow instructions, not guarantees enforced by a runtime.

## Local files and shared documents

The same roles can map to Google Docs and a project spreadsheet. The mapping uses the host's existing authenticated Drive tools and relies on one canonical location for each record. See the [storage mapping](skills/project-continuity-notes/references/storage.md).

Choose one canonical location for each record. For multiple agents, the default is one coordinator writing shared state while workers produce separate outputs. Ownership fields are coordination metadata, not locks.

## Examples and validation

- [Software project context](examples/software/)
- [Research project context](examples/research/)
- [Recorded Codex continuation demo](docs/evaluations/codex-demo.md)
- [Validation scope and recorded results](docs/VALIDATION.md)
- [Distribution and release checklist](docs/DISTRIBUTION.md)

The [helper](skills/project-continuity-notes/scripts/context.py) checks required files and work-record structure, including duplicate IDs, allowed statuses, timestamps, and status-dependent fields. Evidence, link reachability, freshness, and task completion require separate checks. The [validation record](docs/VALIDATION.md) reports which hosts and scenarios were exercised.

## Scope

The skill provides a project convention for keeping context across sessions. Agents read the context, maintain the records, and verify consequential claims.

License: [MIT](LICENSE).
