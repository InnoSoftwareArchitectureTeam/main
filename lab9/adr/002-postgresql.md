# ADR-002 — One PostgreSQL Database

## Status

Proposed.

## Context

Plans, budgets, courses, enrollments, and marks are related. InPlan must prevent overspending, preserve confirmed records, and report on academic results (FR-13/20/21, NFR-07–NFR-10).

## Decision

Use one PostgreSQL database accessed only by the backend, with foreign keys, unique constraints, and transactions.

- Lock the student's budget row, check the limit, and update the allocation and plan item in one transaction. Every allocation change follows this rule.
- Confirm a plan and create enrollments in one transaction, locking the plan and budget while validating. Check plan status and enforce unique student/course/semester registrations to prevent duplicates.
- Retain enrollment credit/cost snapshots. Record plan and mark changes in the same transaction as their audit entries.
- Generate reports with SQL. Use persistent storage, backups, and tested restoration.

## Alternatives

- **Document database:** relationships and cross-record rules need more explicit handling.
- **Database per module:** makes these atomic updates require coordination across databases.

## Consequences

Transactions support consistent updates, and SQL supports reports over related data. The backend still enforces academic rules and permissions. Database failure affects the whole system; migrations, recovery, and reporting load require operational checks.

## Links

[Requirements](../../lab3/task3.md) · [Budget/history rules](../../lab6/task6.md) · [Architecture map](../task9.md)
