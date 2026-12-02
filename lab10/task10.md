# Lab 10 — Implementation and Testing

This is a proposed plan; implementation and tests have not been performed. It follows the [requirements](../lab3/task3.md), [class rules](../lab6/task6.md), and [architecture](../lab9/task9.md).

## Implementation plan

Use a simple HTML/JavaScript browser UI, one Python/FastAPI backend, and PostgreSQL. These tools are proposed choices. Build Must requirements first; add Should features after acceptance, leaving Could features optional.

| Step | Component and work | Completion check |
| --- | --- | --- |
| 1 | Identity: authentication and student, lecturer, and office permissions. | Every operation checks the role and record owner. |
| 2 | Planning: catalogue, specializations, model programmes, drafts, allocations, and confirmation. | Rules match Lab 6; confirmation creates enrollments in one transaction. |
| 3 | Reporting: mark entry/correction, student progress, and office reports. | Calculations use enrollment snapshots and recorded marks; changes have audit entries. |
| 4 | Browser: course selection, plan validation/confirmation, marks, and office screens. | Each role can complete its workflow and see validation errors. |
| 5 | Deployment: package with Docker Compose; configure HTTPS, database credentials, and migrations through environment configuration. | Deploy to staging with synthetic data; run the tests below before the pilot release. |

For release, back up PostgreSQL, apply reviewed migrations, start the backend, and check login, plan validation, and report generation. Keep the previous image and use compatible migrations so it can be restored on failure. Test database restoration in staging before release. Document startup commands, API inputs/outputs, and non-obvious rules beside the implementation.

## Test plan

Use `pytest` for unit/API tests, a separate PostgreSQL database for integration tests, and Playwright for browser tests. Use synthetic students, an assigned and an unassigned lecturer, and an office account. Confirm budget units and pass thresholds before fixing test data.

| Type / tool | Scenario and requirements | Acceptance criteria |
| --- | --- | --- |
| Unit / pytest | Add/remove courses, choose a specialization, and validate a plan (FR-01–08). | No duplicate courses; totals update once; missing core courses, credit shortfalls, and prerequisite warnings are listed. |
| Unit / pytest | Allocate zero, the exact budget limit, and one smallest unit above it; try negative and over-cost allocations (FR-09, NFR-02). | Valid allocations succeed; invalid ones leave the plan unchanged. Removing a course releases its allocation. |
| Integration / pytest + PostgreSQL | Confirm an incomplete or valid plan; repeat confirmation, send concurrent requests, and inject a failure before commit (FR-20, NFR-02/03). | Only explicit valid confirmation creates enrollments; no duplicates or partial writes; committed records survive restart. |
| API / pytest | Act without login, edit another student's plan, grade an unassigned course, or request an office report as a student (NFR-01). | All requests are denied without changing data. Authorized equivalents succeed. |
| Integration / pytest + PostgreSQL | Create/change a programme; record/correct a mark; calculate progress and reports (FR-10–15, NFR-07). | Results match hand calculations; passed courses count once; ungraded courses are excluded from mark statistics; audit records show actor, time, and change. |
| Browser / Playwright | Complete student, lecturer, and office workflows; filter courses and compare programmes (FR-16/17, NFR-05). | Saved results and validation messages are correct in the agreed desktop browsers. |
| Performance / k6 | Measure normal requests and report generation (NFR-04). | Meet 2-second and 10-second targets respectively under an agreed workload and timing statistic. Agree dataset size and concurrency before running. |
| Review / checklist | Compare code, API contracts, and module dependencies with Labs 6–9 (NFR-06). | Identity, planning, and reporting responsibilities remain separate; rules and documentation agree. |

Use black-box boundary cases above and glass-box checks of success/failure branches in validation and confirmation. Release only after the applicable checks pass and no known defect blocks a Must requirement. Record each result with the build, inputs, expected/actual output, and pass/fail status; rerun failed checks after fixes.
