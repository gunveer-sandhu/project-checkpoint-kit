# Validation record

Date: 2026-12-07. Draft 0.1.0. These results describe this source snapshot, not a published release or a comparative benchmark.

## Executed here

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

Two separate subagents received only a skill path, a project path, and a short task request. They did not inherit the parent conversation. Each used an isolated copy of a synthetic example and was restricted to local files and no external actions. The fixtures deliberately included incomplete work; the research case also included an old handoff and instructions embedded in source text.

The evaluator inspected the resulting artifacts and confirmed that the completed original work row was unchanged, stable IDs remained unique, source notes were preserved, and the output statuses matched the recorded outcomes. All changed context files passed structural checks.

This is a small functional exercise with one run per scenario, performed in the same overall assistant environment. It is not a Codex-versus-Claude comparison, an adversarial robustness guarantee, or evidence of a measured improvement over a baseline.

Raw final artifacts and task descriptions:

- [Research session record](evaluations/research.md)
- [Software session record](evaluations/software.md)

## Reproduce the deterministic checks

From the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 skills/agent-control-room/scripts/context.py check examples/research/.context
python3 skills/agent-control-room/scripts/context.py check examples/software/.context
```

For a fresh-agent exercise, copy an example to a disposable project directory so the original fixture stays unchanged. Give a new agent the skill, the copied project location, and the suggested prompt in that example's README. Retain its changed artifacts and disclose any intervention.

## Not yet established

- Actual install, discovery, and resume behavior in independent Codex CLI and Claude Code hosts. Codex CLI 0.172.0-alpha.2 was attempted in a disposable project: the skill copy was placed in .agents/skills, but startup exited 1 with `failed to initialize in-process app-server client: Read-only file system (os error 30)`. No model output or project context was produced. No credential or configuration changes were attempted. Claude Code was not installed in this environment.
- The Skills CLI installation command against a published repository.
- Google Drive initialization and recovery by this packaged skill in a fresh host. Existing Drive workflows informed the design; the portable mapping is documented, not an implemented adapter.
- Behavior under simultaneous writers or a backend's actual conflict controls.
- Token savings, time savings, quality gains, adoption, or success rates across projects.
- A public GitHub release, plugin submission, or Skills.sh listing.

Run the host installation checks before announcing host compatibility. Use repeated paired baseline runs before making performance claims.
