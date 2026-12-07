# Related work and naming

Checked against primary project documentation on 2026-12-07. This is a short positioning review, not an exhaustive landscape or a legal naming clearance.

## Existing approaches

| Project | Relevant overlap |
| --- | --- |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files) | Persistent task plans, findings, progress, session recovery, lifecycle integrations, and coordinator/worker ownership conventions |
| [Agent Skills for Context Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | Filesystem context, memory systems, multi-agent patterns, and reusable context-engineering guidance |
| [Hermes Agent Control Room](https://github.com/shannhk/hermes-agent-control-room) | A control-plane sidecar folder with operating manuals, agent registry, runbooks, recovery notes, task delegation, and bundled skills |
| [Agent Skills specification](https://agentskills.io/specification) | The interoperable packaging format used by this project |

Persistent files, context externalization, progressive disclosure, and session recovery are established ideas. This project should earn adoption through the usefulness of its specific conventions, examples, and maintenance workflow. It should not claim to have invented those ideas or to supersede the projects above.

The intended focus of this draft is a small, domain-independent set of project records: standing instructions, current state, bounded work with evidence, and an explicit continuation cursor. The same logical roles can be mapped to local files or accessible shared documents. Those design choices are inspectable in this package; their practical benefits still need evaluation.

## Working-name collisions

“Agent Control Room” is already used by several projects:

- [andrefelipevsilva/agent-control-room](https://github.com/andrefelipevsilva/agent-control-room): a live monitoring interface for Claude Code agents.
- [baoluong2900/agent-control-room](https://github.com/baoluong2900/agent-control-room): an Electron workspace for managing local AI coding tools.
- [Hermes Agent Control Room](https://github.com/shannhk/hermes-agent-control-room): a particularly close folder-and-operating-methodology use of the name.
- [Agent Control Room](https://agent-cr.com/): a separate product for deterministic agent authorization.

## Release name

**Project Continuity Notes** describes the project records that let a fresh session resume work across domains. A GitHub repository-name search for `project-continuity-notes` returned no matches on 2026-12-07. [GitHub search](https://github.com/search?q=project-continuity-notes+in%3Aname&type=repositories)

## Claims to avoid

Do not describe an instruction-driven workflow as a runtime enforcement system. Do not claim distributed locking, automatic synchronization, guaranteed context retention, exactly-once actions, or measured performance improvement without the corresponding implementation and evidence.

Call this a draft project convention packaged as a skill. An established open standard requires broader agreement and demonstrated interoperability; publishing a repository alone does not establish either.
