# Distribution and release

Status: draft 0.1.0. This document describes the release path; it does not assert that a public repository, directory listing, or plugin submission already exists.

## Package one canonical skill

Keep the installable contents in `skills/agent-control-room/`, with user documentation and examples outside that folder. The [Skills CLI authoring documentation](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md) explicitly supports `skills/<name>/SKILL.md` discovery. Avoid duplicate skill copies and a root `SKILL.md` that would shadow nested content.

The [Agent Skills specification](https://agentskills.io/specification) requires a matching skill/directory name and a useful description in YAML frontmatter. Scripts, references, and assets are optional. Keep the portable core independent of any one host; use host-specific metadata or packaging only where needed.

The current name is provisional. [Related work](RELATED_WORK.md) records existing projects using it. Before launch, choose the final name and update the skill directory, frontmatter, metadata, documentation commands, and any packaging references together.

## Installation routes

The [Skills CLI](https://github.com/vercel-labs/skills) currently requires Node.js 22.20 or later. Its [command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) documents local paths, GitHub sources, specific skill/agent selection, and optional global scope.

From a target project, inspect and install a local checkout:

```bash
npx skills add /absolute/path/to/agent-control-room --list
npx skills add /absolute/path/to/agent-control-room --skill agent-control-room -a codex
```

After publishing, replace `OWNER` with the real GitHub owner:

```bash
npx skills add OWNER/agent-control-room --list
npx skills add OWNER/agent-control-room --skill agent-control-room -a codex
npx skills add OWNER/agent-control-room --skill agent-control-room -a claude-code
```

Choose one agent command as appropriate. Add `-g` only when a personal installation across projects is intended. The CLI also documents release-tag/commit pinning; verify the final tag and installation before presenting a pinned command to users.

Manual installation remains available by copying the complete skill directory into the host's supported path. See the [README](../README.md), [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills), and [Claude Code skill documentation](https://code.claude.com/docs/en/skills). Copying only `SKILL.md` omits resources required by this package.

## Where people find it

| Route | Concrete use |
| --- | --- |
| GitHub | Canonical source, examples, issues, releases, and contribution history |
| Skills.sh | Search and installation-based discovery for a published skill |
| Technical demonstration | Show a fresh agent recovering useful work from saved context |
| Relevant communities | Share a specific workflow and evidence with readers who face that problem |
| Host plugin directories | Optional additional packaging and submission after the portable core works |

The [Skills.sh FAQ](https://skills.sh/docs/faq) says skills appear through installation telemetry and rankings reflect installation counts. Publishing a repository does not establish that this project's entry is present, featured, or useful to users. Verify the actual entry after release, and distinguish installs from GitHub stars and from successful use.

Current [OpenAI documentation](https://learn.chatgpt.com/docs/build-skills) recommends plugins for distributing reusable skills beyond local authoring and repository workflows. [Claude Code](https://code.claude.com/docs/en/skills) also supports skills inside plugins. A skill-only plugin is a possible follow-up package; it is not implemented merely by adding a `SKILL.md`, nor does creating a repository imply directory acceptance.

## A concrete demonstration

Use a small fictional research or software project, with realistic evidence that can be inspected.

1. Show the objective, constraints, and first work item.
2. Complete one bounded part, record its evidence, and checkpoint the remaining work.
3. End that agent session. Start a fresh session with the project location and a short resume request, without supplying the old conversation.
4. Show whether the new agent identifies the correct unfinished task, preserves the constraints, and avoids repeating completed work.
5. Inspect the updated work row and handoff. Include any mistakes or manual intervention in the record.

A short recording can explain the workflow. It is not a comparative benchmark. To make improvement claims, use the same tasks and host settings for a baseline, repeat the runs, preserve raw outputs, and disclose the evaluation conditions. See [validation](VALIDATION.md).

## Release checklist

- [ ] Resolve the working name and inspect all commands for stale paths.
- [ ] Confirm the repository contains only public-safe templates, fictional examples, and intended source files.
- [ ] Review the license, authorship, and dependency declarations.
- [ ] Run the helper checks and recorded test suite on the release candidate.
- [ ] Exercise the complete local install and resume flow in clean Codex and Claude Code projects; record versions and outcomes.
- [ ] Test every README command against the release layout and the actual public repository URL.
- [ ] State exactly which storage mappings and hosts have been exercised.
- [ ] Publish a tagged release with concise notes and known limitations.
- [ ] Verify the Skills.sh entry when it exists; add only working badges and links.
- [ ] Share the demo and invite concrete failure reports from early users.

Do not fabricate adoption metrics, compatibility claims, endorsements, or benchmark improvements. Useful feedback includes whether someone resumed a real project successfully, which context was missing, and what maintenance burden the workflow created. Stars are an optional visibility signal; this release does not promise them.
