# Lab 9 — Architecture Map and ADRs

InPlan helps students manage individual study plans. Lecturers assign marks, and academic office employees manage model programmes and academic reports.

## Architecture map

![InPlan architecture map with legend](architecture-map.svg)

[Editable draw.io diagram](architecture-map.drawio) · [Full-size SVG](architecture-map.svg)

The browser calls one backend application. Its internal modules handle identity and access, course selection and plan validation, and academic administration and reporting. All modules use one relational database. Authentication and permission checks run on the backend for every protected operation; the browser never accesses the database directly.

This is a proposed architecture, based on the [Lab 3 requirements](../lab3/task3.md) and [Lab 6 design](../lab6/task6.md), not an implemented system. The source revision is [`cb74f12`](https://github.com/InnoSoftwareArchitectureTeam/main/tree/cb74f12daf43cdd14d26269015284006c9b0428f). No external integrations are required by this baseline.

## Architecture decisions

| ADR | Requirement drivers |
| --- | --- |
| [001 — Modular monolith](adr/001-modular-monolith.md) | Browser access, role-based security, separation of responsibilities, and changeable academic rules (NFR-01–NFR-06, NFR-15–NFR-17). |
| [002 — One PostgreSQL database](adr/002-postgresql.md) | Budget limits, consistent updates, persistent academic records, and reporting (FR-13, FR-20–FR-21, NFR-07–NFR-10). |

These ADRs use a standard structure: Status, Context, Decision, and Consequences.
