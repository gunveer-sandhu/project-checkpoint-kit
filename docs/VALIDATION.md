# Validation record

Updated 2026-12-12. See the [Checkpoint Drive v0.5.0 compatibility checks](#checkpoint-drive-v050-compatibility) for the current checkout and the [kit v0.5.0 checks](#v050-preview-checks) for the published preview.

## Original draft

| Check | Observed result | What it establishes |
| --- | --- | --- |
| Skill-creator frontmatter/structure validation | Passed | The skill package meets that validator's structural rules |
| Python helper unit suite | 15 tests passed on Python 3.12.16, Linux | Covered helper behavior under the supplied temporary-directory cases |
| Real bundled-template initialization | Created all four expected files | The distributable templates can be resolved and rendered |
| Real bundled-template check | Passed with zero work rows | A fresh scaffold has valid structure |
| Second initialization at same location | Refused with exit code 2; no overwrite | Existing context is protected on that exercised path |
| Both synthetic example directories | Structural checks passed | Their initial record schemas are valid |
| Fresh agent: research fixture | Completed missing findings and reconciled stale handoff | One observed successful resume from saved context |
| Fresh agent: software fixture | Drafted local release notes while preserving an unknown release outcome | One observed successful partial-progress/recovery case |
| Codex CLI host smoke test | Blocked during host startup before model output | The host's state directory was read-only; discovery and invocation remain unverified |

The helper tests cover duplicate and empty IDs, unsupported statuses, status-dependent required fields, timestamp timezone/future checks, malformed CSV, BOM and quoted multiline CSV, missing inputs, symlinks, literal project names, and read-only check output.

The Python 3.10+ target has not been executed on every supported Python version or operating system. A passing CSV record with a nonempty evidence field can still contain false evidence.

## Fresh-session method

Before the rename, two separate subagents received only a skill path, a project path, and a short task request. They did not inherit the parent conversation. Each used an isolated copy of a synthetic example and was restricted to local files and no external actions. The fixtures deliberately included incomplete work; the research case also included an old handoff and instructions embedded in source text.

The evaluator inspected the resulting artifacts and confirmed that the completed original work row was unchanged, stable IDs remained unique, source notes were preserved, and the output statuses matched the recorded outcomes. All changed context files passed structural checks.

This is a small functional exercise with one run per scenario, performed in the same overall assistant environment. It is not a Codex-versus-Claude comparison, an adversarial robustness guarantee, or evidence of a measured improvement over a baseline.

Raw final artifacts and task descriptions:

- [Research session record](evaluations/research.md)
- [Software session record](evaluations/software.md)

## v0.1.0 preview checks

| Check | Observed result |
| --- | --- |
| Bundle and checkout | Bundle SHA-256, restored commit, and all 43 original source files matched the handoff and checksum manifest |
| Renamed package | Frontmatter and structure validation passed |
| Helper on Windows, Python 3.14.0 | 14 tests passed. The symlink test skipped because the account lacked permission to create symlinks. The original Linux run passed all 15 tests |
| Real templates and fixtures | Both fixture checks passed. A fresh scaffold passed with four files and zero rows. A repeat `init` exited 2 and preserved all four files byte for byte |
| Local installation, Skills CLI 1.10.1 | Listed one skill and installed it from the checkout into disposable Codex and Claude Code projects. All 14 package files matched the source |

### Codex CLI

The desktop-bundled CLI (0.174.0-alpha.17) started model turns on Windows, then failed to start its shell with `registered Core process has no package identity`. The standalone npm CLI (0.174.0) ran in its own native Windows workspace-write sandbox.

The standalone app server listed `project-continuity-notes` as an enabled repository skill at the installed path. An explicit `$project-continuity-notes` prompt initialized an operations fixture and recorded missing evidence as a blocked work item. Two independent research chats then completed Beta and Gamma in order. The second chat opened the installed skill and completed Gamma using the saved files. The [recorded demo](evaluations/codex-demo.md) includes the prompts and checked outcomes.

### Claude Code

Claude Code 2.1.121 listed the installed skill and its slash command on startup. The configured OAuth token returned HTTP 401 before the model could execute the task. Initialization and fresh-session recovery on this host still need a working sign-in.

### Google Drive

One authenticated operator exercised the documented mapping in a private, disposable Drive folder. A synthetic CSV became a native Work tab. The Start Here Doc linked to the Work tab, Current State, Handoff, and a synthetic source note. The operator resolved R-002 by stable ID, updated its status and evidence in a bounded range, and read back the updated row and its unchanged neighbors. The State and Handoff Docs both pointed to R-003 after readback.

This check used the connected Docs and Sheets tools in the same chat. Fresh-host invocation with Drive access remains to be exercised.

## v0.2.0 preview check

A fresh standalone Codex CLI 0.174.0 chat used `$project-checkpoint-kit` to resume the synthetic research project. It preserved Alpha's completed work row and all source files, finished Beta and Gamma with one sourced finding per tool, and updated the handoff. The changed context passed the structural checker. Both bundled fixtures passed, and the Windows helper suite passed 14 tests with one symlink test skipped for account permissions.

## v0.3.0 preview checks

Standalone Codex CLI 0.174.0 asked for a storage choice in one clean project and for missing goal details in another. Both chats paused before creating context files. With a brief and a chosen location, a separate setup saved the handoff recipient, checkpoint timing, and review preference. The next chat proposed an action and waited for review before opening the task source or changing work.

The four manually copied starter files passed the structural checker. In a separate synthetic example, a fresh chat used the README resume prompt and project files to finish both open tasks and preserve the completed work.

## Agent team coordination

Two standalone Codex CLI 0.174.0 worker chats used the v0.3.0 skill in one disposable research project. Their runs overlapped. Each wrote its assigned note, and file hashes confirmed the shared ledger, handoff, report, and sources were unchanged during the worker phase. A separate coordinator chat verified the notes, integrated them into the report, preserved the completed Alpha row, and updated the shared records. The final context passed the structural checker. [Agent team demo](evaluations/agent-team-demo.md)

## v0.3.1 preview checks

In one synthetic local project, a Codex subagent created the four context records and previewed an exact addition to the existing `AGENTS.md`. The file was byte-identical to its original before approval. After explicit approval in the fixture, the agent applied the addition and preserved the original instructions. The local structure checker and all 15 existing helper tests passed.

## Checkpoint Drive integration checks

The installed kit and Checkpoint Drive v0.3.0 were exercised in Codex with one fictional project and a connected Google account. Two fresh agents received the same project name. One request named the kit and asked for a draft and any outstanding choice. The other asked only to continue the named project. Both agents were given a folder boundary and read-only access. The evaluator restated the user's permission for the fixture when the agents encountered an earlier access restriction. Neither received the decisions or the next task in the prompt.

Both agents loaded the kit, followed its instructions to load Checkpoint Drive and used the connected Drive and Sheets tools. They retrieved the handoff, drafted the requested item, applied the newer accepted decision and kept a proposal open. The explicit kit run used one scoped search, one metadata read and one cell read covering all seven tabs. Neither run changed Drive.

In a separate offline exercise, an agent planned a decision replacement and a checkpoint using simulated connector replies. After an append timed out, the agent used the matching readback to avoid a duplicate. This exercise covered reasoning about a save. It did not exercise a live write through the kit.

The standalone kit passed frontmatter validation, all 15 helper tests and both bundled fixture checks. A clean extraction of its 14-file archive matched the installed files and initialized and checked a disposable local project. An agent given only the kit and a copy of the research example identified the unfinished work despite a stale handoff. It also saw the example README, which describes the intended outcome.

These exercises check individual outcomes. Host skill selection still depends on the request and the available skills. To repeat the Drive exercise, use a disposable project with a replaced decision, a separate proposal and a checkpoint with a specific writing task. In a fresh session, ask to continue the named project without describing the task. Verify the draft, the decision applied, the choice left open and the absence of writes.

## v0.5.0 preview checks

The kit and Checkpoint Drive v0.4.0 were installed together in Codex. Three separate agent runs used one new fictional Google Doc and an empty, private memory Sheet. Their scope was limited to this fixture. The test coordinator restated the later authorization for fictional records when earlier read-only instructions conflicted with the live test.

1. A migration preview produced four records with source locations. The coordinator approved this exact fixture plan. The agent verified the four writes by ID. Repeating the preview produced four skips and no new rows. The source document retained its revision and text.
2. A second agent received the new publication day and permission to maintain that memory as the only writer. Its prompt did not ask for a checkpoint. The agent appended a successor to the previous decision and one handoff. It verified that only those two rows changed.
3. A third agent received a continuation request with a project name, a read-only boundary and a request to draft the next item. It used the replacement day, preserved the fictional-data qualification and left the unresolved proposal open. It did not receive the answer in its prompt.

The local helper passed all 15 tests. A new scaffold and both existing example fixtures passed structural checks. The companion's [interoperability checks](https://github.com/gunveer-sandhu/checkpoint-drive/blob/v0.4.0/docs/interoperability.md) include a local server connection from Claude Code. The model request failed at authentication, so Claude's end-to-end behavior remains unverified.

## Checkpoint Drive v0.5.0 compatibility

The kit v0.5.1 candidate passed the 16 Python tests, both example checks and five offline tests against the [released companion](https://github.com/gunveer-sandhu/checkpoint-drive/tree/a9a917c2565b5f0386fca9d253604121166fb777/skills/checkpoint-drive). The offline tests use fictional records and temporary storage.

- The kit points to the companion's installed guides and recommends its v0.5.0 skill folder.
- A seven-tab resume and a graph lookup agree on the replacement decision. A proposal stays pending.
- A synthetic vector gives the proposal the closest match. The accepted decision still applies. A direct edit to its text takes effect even with an outdated vector.
- Separate helper processes stage and recover an offline handoff. A read-only refresh leaves it queued. A simulated matching readback clears it.
- History lookup finds an archived handoff only when given the archive. The active handoff stays current.

In a separate read-only exercise, a fresh agent received the two skill paths, a fictional export question and simulated connector responses. It applied the replacement format, kept the proposed format open, identified the next step and first archived handoff, and reported an unsynced edit separately. The prompt supplied the records, including a deliberately outdated search hit. This exercise checks how the agent interprets the instructions. Live Drive access, host discovery and model quality were outside its scope.

## Readiness checks in this checkout

The kit checks both the published Checkpoint Drive v0.5.0 and the [companion with readiness support](https://github.com/gunveer-sandhu/checkpoint-drive/pull/28). The second suite runs the same fictional handoff tests plus a search coverage test. It uses a process without a model, a directly edited decision and links to both a current and a replaced record. It also inspects a pending upload in a new process and verifies that the queued edit survives.

In a separate read-only exercise, a fresh agent received the two skill paths and fictional status responses. It distinguished eight current vectors out of nine from a previous query that compared none. It also distinguished one queued edit from three proposals. The exercise used supplied responses and did not test live Drive or automatic host selection.

## Reproduce the deterministic checks

From the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 skills/project-checkpoint-kit/scripts/context.py check examples/research/.context
python3 skills/project-checkpoint-kit/scripts/context.py check examples/software/.context
```

For the optional integration suite, use Node 22.14 or later and a separate checkout of Checkpoint Drive v0.5.0 at `../checkpoint-drive`. The required GitHub check fetches the exact release commit above. The tests need no Google account, model download or package installation.

```bash
node tests/checkpoint-drive.mjs ../checkpoint-drive/skills/checkpoint-drive
```

For the additional checks, use a checkout of the readiness commit pinned in [the workflow](../.github/workflows/kit-checks.yml) at `../checkpoint-drive`.

```bash
node tests/checkpoint-drive.mjs ../checkpoint-drive/skills/checkpoint-drive --readiness
```

For a fresh-agent exercise, copy an example to a disposable project directory so the original fixture stays unchanged. Give a new agent the skill, the copied project location, and the suggested prompt in that example's README. Retain its changed artifacts and disclose any intervention.

## Open validation

- End-to-end Claude Code execution and the packaged Codex Windows shell. The original draft also recorded a Codex 0.172.0-alpha.2 startup failure on a read-only filesystem.
- Recovery after an interrupted live Drive write across distinct hosts. The disconnected-write exercise currently uses synthetic storage.
- Simultaneous writes to the same shared record and backend conflict controls.
- Token savings, time savings, quality gains, adoption, or success rates across projects.
- Plugin submission and Skills.sh listing.

Use repeated paired baseline runs before making performance claims.
