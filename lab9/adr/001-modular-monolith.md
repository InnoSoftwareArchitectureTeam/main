# ADR-001 — Use a modular monolith

## Status

Proposed — 2026-11-12.

## Context

InPlan needs browser access (NFR-15), authentication and role-based permissions (NFR-01–NFR-06), separation of responsibilities (NFR-16), and academic rules that can change independently (NFR-17). The repository does not establish a need for independently deployed services or specify production workload.

## Decision

Use a browser interface and one backend application, organized into three internal modules:

- **Identity and access:** authentication, roles, and ownership/teaching permissions.
- **Study planning:** course catalogue, specializations, model programmes, plan validation, and budget allocation.
- **Academic records and reporting:** enrollments, marks, progress, and reports.

The browser calls the backend over HTTPS using JSON. The backend enforces permissions and validation. Modules communicate through internal interfaces in the same process and share one database. The backend is deployed as one unit.

Compared with microservices, this avoids service discovery, remote calls between modules, and distributed transactions. Compared with an unstructured monolith, explicit module interfaces make academic-rule changes easier to isolate. No backend framework is selected by this decision.

## Consequences

- Development, deployment, and end-to-end debugging remain simple.
- Shared in-process rules support consistent plan validation and progress calculations.
- Modules cannot be deployed or scaled independently; a backend failure affects all functions.
- Module boundaries must be maintained through interfaces and code review. The architecture alone does not prove response-time or capacity requirements.

Sources: [Lab 3 requirements](../../lab3/task3.md), [Lab 6 responsibilities](../../lab6/task6.md).
