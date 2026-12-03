# ADR-001 — Modular Backend

## Status

Proposed.

## Context

InPlan needs access control (NFR-01) for planning and reporting workflows. Separate modules are a design choice; independent service deployment is not required.

## Decision

Use one backend with identity, planning, and reporting modules. The browser uses HTTPS/JSON; modules call each other internally.

## Alternatives

Microservices add network and deployment work. An unstructured monolith mixes responsibilities.

## Consequences

Deployment is simple. Modules cannot scale separately, and a backend failure affects all features. Reviews must preserve module boundaries.

## Links

[Requirements](../../lab3/task3.md) · [Map](../task9.md)
