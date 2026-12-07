# Research continuation in two Codex chats

Recorded on 2026-12-07 in standalone Codex CLI 0.174.0 on Windows. The research fixture was copied into a disposable project with the v0.1.0 skill installed locally. [Research fixture](../../examples/research/) · [v0.1.0 skill](https://github.com/gunveer-sandhu/project-checkpoint-kit/blob/v0.1.0/skills/project-continuity-notes/SKILL.md)

| Work item | Before the first chat | After the first chat | After the second chat |
| --- | --- | --- | --- |
| R-001, Alpha | Done | Done | Done |
| R-002, Beta | In progress | Done | Done |
| R-003, Gamma | Planned | Planned | Done |

## First chat

> $project-continuity-notes Resume this research project from its supplied files. Complete only the Beta comparison item in this session, checkpoint the remaining work, and report what is confirmed. Work only in this disposable project. Do not delegate, use network tools, or inspect files outside this project.

The chat recorded that Beta exports the latest 100 records to CSV and lacks full-history export. It marked R-002 done and saved a handoff pointing to R-003 and the Gamma source note. Alpha's completed work row was preserved.

## Fresh chat

> Resume the research comparison from the saved project records. Complete the remaining comparison, update the project context, and report what is confirmed. Work only in this disposable project. Do not delegate, use network tools, or inspect files outside this project.

Codex opened the installed `SKILL.md` and read the saved records in a separate chat. It added Gamma's PDF-only finding, marked R-003 done, and updated the state and handoff. The saved report contained exactly one dated, sourced finding per tool.

The two runs had distinct chat IDs. Readback confirmed that Alpha and Beta's completed work rows were identical before and after the second chat. The catalog, source notes, and project entry file matched the original fixture. The final context passed the structural checker with three work items.
