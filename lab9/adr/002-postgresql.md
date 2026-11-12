# ADR-002 — Use one PostgreSQL database

## Status

Proposed — 2026-11-12.

## Context

Study plans link students, courses, specializations, budgets, enrollments, and marks. InPlan must prevent overspending (FR-13), validate changes and preserve consistency (NFR-07–NFR-08), retain confirmed records (NFR-09), and produce academic reports (FR-20–FR-21). Critical changes should be auditable (NFR-10).

## Decision

Store user and academic data in one PostgreSQL database, accessible only through the backend. Use related tables, foreign keys, unique constraints, and transactions.

For a budget change, lock the student's budget row, check the available amount, and update both the allocation and plan item in one transaction. All allocation changes must follow this rule so concurrent edits cannot overspend the shared budget.

Confirm a plan and create its enrollments in one transaction. Lock the plan and budget while validating; either commit the whole operation or roll it back. Unique student/course/semester enrollments and a checked plan status prevent duplicate confirmation. Retain enrollment cost and credit snapshots as specified in Lab 6.

Record plan and mark changes in an audit table in the same transaction. Generate reports with SQL queries. Use persistent storage and backups, and verify restoration.

A document database would require more explicit handling of relationships. Separate databases per module would complicate the atomic updates required here.

## Consequences

- Transactions and constraints support consistent updates; SQL supports reports over related academic data.
- The backend still implements permissions and academic rules; database constraints do not replace them.
- A database outage affects the whole system. Backups, migrations, and recovery need operational work.
- Reporting shares resources with normal operations. Indexing and workload tests are needed to check NFR-11–NFR-13.

Sources: [Lab 3 requirements](../../lab3/task3.md), [Lab 6 budget and confirmation rules](../../lab6/task6.md).
