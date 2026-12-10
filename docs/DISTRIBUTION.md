# Distribution and release

Version 0.3.1 is a Codex-tested preview. The tagged GitHub release is the distribution source. [Release notes](https://github.com/gunveer-sandhu/project-checkpoint-kit/releases/tag/v0.3.1)

## Package one canonical skill

Keep the installable contents in `skills/project-checkpoint-kit/`, with user documentation and examples outside that folder. The [Skills CLI authoring documentation](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md) explicitly supports `skills/<name>/SKILL.md` discovery. Avoid duplicate skill copies and a root `SKILL.md` that would shadow nested content.

The [Agent Skills specification](https://agentskills.io/specification) requires a matching skill/directory name and a useful description in YAML frontmatter. Scripts, references, and assets are optional. Keep the portable core independent of any one host; use host-specific metadata or packaging only where needed.

Use **Project Checkpoint Kit** as the display name and `project-checkpoint-kit` as the skill and repository slug. See [the naming decision](RELATED_WORK.md#release-name).

## Installation routes

The [Skills CLI](https://github.com/vercel-labs/skills) currently requires Node.js 22.20 or later. Its [command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) documents local paths, GitHub sources, specific skill/agent selection, and optional global scope.

From a target project, inspect and install a local checkout:

```bash
npx skills add "/absolute/path/to/project-checkpoint-kit" --list
npx skills add "/absolute/path/to/project-checkpoint-kit" --skill project-checkpoint-kit -a codex --copy
```

From a target project, inspect or install the tagged preview.

```bash
npx skills add gunveer-sandhu/project-checkpoint-kit@v0.3.1 --list
npx skills add gunveer-sandhu/project-checkpoint-kit@v0.3.1 --skill project-checkpoint-kit -a codex --copy
npx skills add gunveer-sandhu/project-checkpoint-kit@v0.3.1 --skill project-checkpoint-kit -a claude-code --copy
```

Choose the command for your host. A personal installation across projects uses `-g`. The [validation record](VALIDATION.md#claude-code) documents the Claude Code sign-in needed for a full run.

Use `project-continuity-notes` as the skill name when installing the earlier v0.1.0 tag. [v0.1.0 release notes](https://github.com/gunveer-sandhu/project-checkpoint-kit/releases/tag/v0.1.0)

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

Use a small fictional project with evidence that can be inspected. The [recorded Codex demo](evaluations/codex-demo.md) shows one research comparison across two fresh chats.

1. Show the objective, constraints, and first work item.
2. Complete one bounded part, record its evidence, and checkpoint the remaining work.
3. End that agent session. Start a fresh session with the project location and a short resume request, without supplying the old conversation.
4. Show whether the new agent identifies the correct unfinished task, preserves the constraints, and avoids repeating completed work.
5. Inspect the updated work row and handoff. Include any mistakes or manual intervention in the record.

A short recording can explain the workflow. It is not a comparative benchmark. To make improvement claims, use the same tasks and host settings for a baseline, repeat the runs, preserve raw outputs, and disclose the evaluation conditions. See [validation](VALIDATION.md).

## Release checklist

- [x] Resolve the working name and inspect all commands for stale paths.
- [x] Confirm the repository contains only public-safe templates, fictional examples, and intended source files.
- [x] Review the license, authorship, and dependency declarations.
- [x] Run the helper checks and recorded test suite on the release candidate.
- [x] Exercise the complete local install and resume flow in a clean Codex project.
- [ ] Complete the Claude Code flow after restoring authentication. Local installation and discovery passed.
- [x] State which storage mappings and hosts were exercised in the [validation record](VALIDATION.md).

Record the tagged installation check and known limitations in the GitHub release notes. Verify the Skills.sh entry before linking it.

Do not fabricate adoption metrics, compatibility claims, endorsements, or benchmark improvements. Useful feedback includes whether someone resumed a real project successfully, which context was missing, and what maintenance burden the workflow created. Stars are an optional visibility signal; this release does not promise them.
