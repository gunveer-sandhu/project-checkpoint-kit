# Agent team demo

Two worker chats shared one fictional research project and saved their findings in separate files. A fresh coordinator chat checked the evidence, merged their results, and updated the common records. The exercise used the v0.3.0 skill and standalone Codex CLI 0.174.0 on Windows. [Research fixture](../../examples/research/)

```mermaid
flowchart LR
    Work["Shared work list"] --> Beta["Worker on R-002"]
    Work --> Gamma["Worker on R-003"]
    Beta --> NoteB["Beta evidence note"]
    Gamma --> NoteG["Gamma evidence note"]
    NoteB --> Coordinator
    NoteG --> Coordinator
    Coordinator --> Handoff["Updated work list and handoff"]
```

| Work ID | Assigned work | Result |
| --- | --- | --- |
| R-001 | Alpha was already complete | The coordinator preserved the existing finding and work row. |
| R-002 | Check Beta's CSV export | The worker saved `artifacts/R-002.md` with the latest-100-record limit and the lack of full-history export. |
| R-003 | Check Gamma's CSV export | The worker saved `artifacts/R-003.md` with evidence that Gamma exports PDF only. |

The worker runs overlapped. The shared project files had the same hashes before and after their work. The coordinator checked each note against the original source, recorded both the worker note and source in the work ledger, and closed the remaining tasks. The final report had one dated finding per tool, and the shared context passed the structural check.

## Try the same workflow

1. Copy the research fixture into a disposable folder. Assign R-002 and R-003 to different workers in `WORK.csv` and give each a separate output path.
2. Start both worker chats with access to the same project. Tell each its work ID and output path.
3. Once both notes are ready, open a fresh coordinator chat. Ask it to verify the notes, integrate supported findings, and update the shared ledger, state, and handoff.

**Worker prompt**

> Use Project Checkpoint Kit. Read the project entry and the work row assigned to you. Save one note at your assigned output path with the work ID, finding, source, and observation date. The coordinator owns the shared records.

**Coordinator prompt**

> Read the shared records and both worker notes. Verify each finding against the supplied sources, preserve confirmed prior work, and record the verified results and next action in the shared context.
