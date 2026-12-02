# ADR-001 — Modular Monolith

## Status

Proposed.

## Context

InPlan needs browser access, role-based permissions, separate responsibilities, and changeable academic rules (NFR-01–NFR-06, NFR-15–NFR-17). The pilot has no established need for independently deployed services.

## Decision

Use one backend with three internal modules:

- **Identity and access:** authentication and role/ownership checks.
- **Study planning:** catalogue, specializations, programmes, plans, validation, and budget allocation.
- **Academic records and reporting:** enrollments, marks, progress, and reports.

The browser uses HTTPS/JSON. Modules call internal interfaces and share one database; the backend is deployed as one unit. No backend framework is selected here.

## Alternatives

- **Microservices:** allow independent deployments but add network failures and distributed transactions without a demonstrated need.
- **Unstructured monolith:** equally simple to deploy, but mixes rules and makes unrelated changes harder to isolate.

## Consequences

Deployment and debugging are simple, and rules can be reused in one process. Modules cannot scale or deploy independently, and a backend failure affects all functions. Code review must preserve module boundaries; capacity and response times still need testing.

## Links

[Requirements](../../lab3/task3.md) · [Class design](../../lab6/task6.md) · [Architecture map](../task9.md)
