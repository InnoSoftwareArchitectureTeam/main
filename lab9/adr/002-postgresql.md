# ADR-002 — PostgreSQL

## Status

Proposed.

## Context

Plans, budgets, enrollments, and marks need consistent storage and reports (FR-05, FR-09, NFR-02, NFR-03).

## Decision

Use one PostgreSQL database behind the backend. Lock the student's plan when changing allocations or confirming. Validate and save the complete change in one transaction. Unique student/course/semester records prevent duplicate enrollment. Keep audit entries, backups, and tested restoration.

## Alternatives

Document storage makes relationships less direct. Separate databases complicate atomic updates.

## Consequences

Transactions and SQL simplify consistency and reporting. Database failure affects the whole system; migrations, recovery, and report load need testing.

## Links

[Requirements](../../lab3/task3.md) · [Rules](../../lab6/task6.md) · [Map](../task9.md)
