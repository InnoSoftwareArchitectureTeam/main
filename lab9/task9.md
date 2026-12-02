# Lab 9 — Architecture and Decisions

![InPlan architecture](architecture-map.svg)

A browser calls one backend over HTTPS/JSON. The backend checks permissions and runs three internal modules: identity, study planning, and academic records/reporting. It stores data in one PostgreSQL database; the browser has no direct database access.

This proposed architecture supports the [Lab 3 requirements](../lab3/task3.md) and [Lab 6 classes](../lab6/task6.md). Internal modules share one deployment. No external integration is required by the current baseline.

| Decision | Main reason |
| --- | --- |
| [ADR-001: Modular monolith](adr/001-modular-monolith.md) | Simple deployment with separate responsibilities and changeable academic rules. |
| [ADR-002: PostgreSQL](adr/002-postgresql.md) | Atomic budget/plan updates, retained records, and relational reports. |

Both ADRs include context, decision, alternatives, consequences, and source links.

[Editable draw.io map](architecture-map.drawio) · [SVG](architecture-map.svg)
