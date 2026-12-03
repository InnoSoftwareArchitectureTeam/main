# Lab 6 — Classes

![Class diagram](class-diagram.svg)

**10 classes**, each with attributes, methods, visibility, and parameters. The diagram has five relationship types, multiplicities on every association, and `in`/`out` parameters.

| Classes | Responsibility |
| --- | --- |
| User, Student, Lecturer, Office | Authentication, planning, grading, and office actions. |
| StudyPlan, Course, Specialization | Selected courses, allocations, totals, and specialization checks. |
| Programme | A reusable group of courses. |
| Enrollment | A confirmed course registration and its final mark. |
| Report | Academic results grouped by field or specialization. |

## Rules

- **Simplifying assumption:** each student has one active plan. Confirmed plans are read-only; enrollments retain academic history independently of the active plan.
- Drafts may be incomplete but cannot select a course twice. Adding a course starts its allocation at zero. Allocations stay between zero and course cost; their sum cannot exceed the student's budget. Removing a draft course releases its allocation. `getBudget()` is the student's budget limit.
- Confirmation requires available courses, full funding, all core courses, and enough eligible academic credits. Missing prerequisites produce warnings. Confirm atomically and reject duplicate enrollment; confirmation rechecks the rules.
- Enrollment stores credit/cost and specialization snapshots, plus one final mark. Authorized lecturers may correct it. Count each passed eligible course once, using its earliest currently passing enrollment's credit snapshot (ties by enrollment ID); completion also requires all core courses. Report only recorded marks in mark statistics; an empty set yields no average or pass rate, not zero.
- NFR-01 access checks apply to every operation. Budget units, pass thresholds, and amendment rules still need confirmation.

The diagram shows key methods, not every screen operation. Catalogue filtering and report calculations use these same records. Separate validator, budget, mark, and progress-result classes are unnecessary here.

[Source](class-diagram.puml) · [PDF](class-diagram.pdf) · [Requirements](../lab3/task3.md)
