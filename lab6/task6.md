# Lab 6 — Class Diagram

![InPlan class diagram](class-diagram.svg)

[Editable source](class-diagram.puml) · [SVG](class-diagram.svg) · [PDF](class-diagram.pdf)

This is a proposed design for the [Lab 3 requirements](../lab3/task3.md). It has **16 classes**, each with attributes, operations, visibility, and a parameterized operation. Every association has multiplicities at both ends. Persistence and access checks still need implementation and testing.

## Responsibilities

| Classes | Responsibility and requirement coverage |
| --- | --- |
| User, Student, Lecturer, AcademicOfficeEmployee | Identity and role-specific actions. Students browse courses; lecturers grade assigned courses; the office manages programmes and reports. FR-01/02/14–FR-18, FR-20/21/25; NFR-01–NFR-06. |
| Course, Specialization, ModelStudyProgramme | Course details, prerequisites, eligible/core courses, and reusable programmes. FR-02/05/06/14/15/23/24. |
| StudyPlan, PlanItem | Selected courses, totals, validation, allocation, and explicit confirmation. FR-03–FR-13/28. |
| CreditBudget, ValidationResult | Shared budget limit and validation errors/warnings. FR-09–FR-13. |
| Enrollment, Mark | Confirmed course registrations and final marks. FR-16/17. |
| ProgressService, AcademicProgress | Earned credits and specialization completion. FR-18/19/22. |
| AcademicReport | Report scope, summary statistics, and export. FR-20/21. |

Field of study is a string on Course and Specialization. Browsing belongs to Student, validation to StudyPlan, and report creation to AcademicOfficeEmployee. Separate catalogue, field, validator, and report-service classes are unnecessary for this model. Role objects describe domain responsibilities; they are not HTTP endpoints.

## UML notation

| Relationship | Example and meaning |
| --- | --- |
| Generalization | Student inherits User's identity and authentication. |
| Association | One Student owns zero or more StudyPlans; each plan has one owner. |
| Composition | StudyPlan owns its PlanItems; an item has no independent lifetime. |
| Shared aggregation | ModelStudyProgramme groups Courses, which survive its deletion. |
| Dependency | ProgressService creates AcademicProgress during a calculation. |

Diamonds point to the owner/group. Generalizations and dependencies do not need multiplicities. `+`, `-`, and `~` mean public, private, and package visibility.

In `confirm(in actor : Student, out result : ValidationResult)`, `actor` is an input. `result` is created for the caller and contains errors or warnings even if confirmation fails. The Boolean return says whether confirmation succeeded.

## Rules and assumptions

The following rules make the proposed design concrete. University-specific values and policies need stakeholder confirmation.

1. **Access:** authenticate protected operations. Students edit only their own plans; lecturers grade only assigned courses; programme management and reports require the office role. The initial model gives an account one role.
2. **Courses:** field names use a controlled vocabulary. Credits and costs cannot be negative. A specialization's nonempty core-course set is a subset of its eligible courses. Reject duplicate plan courses and cyclic/self prerequisites. Empty catalogue filters mean “all”; `compareWith(plan)` returns programme courses missing from the plan.
3. **Budget:** academic credits and budget units are separate. One student's budget covers all retained plans, including confirmed allocations. Keep `0 <= allocated <= limit` and each item's allocation between zero and course cost. Editing an allocation or removing a draft item updates the item and shared budget atomically; concurrent changes must not overspend.
4. **Confirmation:** drafts may be incomplete. Confirmation requires an owner, specialization, all core courses, enough eligible credits, available courses, and full funding. Missing prerequisites produce warnings. Confirm the plan and create enrollments atomically; failure creates none. Repeating confirmation creates no duplicates. Confirmed plans are read-only until an amendment policy is agreed.
5. **History:** an enrollment belongs to one student, course, and semester. Keep registrations and marks independently of plan deletion; store credit and cost snapshots at enrollment. Each enrollment has at most one final mark. Revising it requires an authorized lecturer and a value in the university's grading scale. The author link is not a full audit history.
6. **Progress:** count passed, eligible courses once, using the earliest passing enrollment's credit snapshot. `remainingCredits = max(0, requiredCredits - earnedCredits)`. Cap the percentage at 100; specialization completion also requires every core course, so callers use `isComplete(true)`. The pass threshold is a shared university rule. Required credits must be positive.
7. **Reports:** the office generates reports by course field or the specialization of a confirmed plan. Count distinct students; calculate average mark and pass rate over graded enrollments only. Empty sets have absent statistics. These metrics are proposed because the requirements do not prescribe exact report columns.

Optional recommendations and the combined dashboard are not modeled. Audit history and transactional storage are covered by [ADR-002](../lab9/adr/002-postgresql.md). [Lab 7](../lab7/task7.md) uses these classes for interactions; [Lab 8](../lab8/task8.md) describes their states.
