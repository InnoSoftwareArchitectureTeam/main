# Lab 3 — Requirements

InPlan supports student study plans and staff academic records. Requirements are proposals based on [Lab 2 questions](../lab2/task2.md), not confirmed interviews. Existing IDs are retained.

## Functional requirements

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-01 | Students browse courses with prerequisites, credits, field, and cost. | Must |
| FR-02 | Students add/remove draft courses; credit and cost totals update. | Must |
| FR-03 | Students choose a specialization and see its core courses. | Must |
| FR-04 | Plan validation shows missing core courses, credit shortfalls, and prerequisite warnings. | Must |
| FR-05 | Students allocate course funding within course costs and their budget. | Must |
| FR-06 | The academic office creates/edits model programmes with course lists. | Must |
| FR-07 | Assigned lecturers record or correct course marks. | Must |
| FR-08 | Students view their academic record: marks, specialization progress, and remaining credits. | Must |
| FR-09 | The academic office generates performance reports by field or specialization. | Must |
| FR-10 | Students filter courses by field, credits, and specialization. | Should |
| FR-11 | Students explicitly confirm valid plans to create enrollments once. Invalid confirmation changes nothing. | Must |

## Non-functional requirements

| ID | Requirement | Priority |
| --- | --- | --- |
| NFR-01 | Require login. Students access only their own academic records; lecturers access assigned courses; programme management and reports require the office role. | Must |
| NFR-02 | Reject invalid changes; save valid changes completely or not at all, including concurrent edits. | Must |
| NFR-03 | Committed plans and marks survive an application restart. | Must |
| NFR-04 | At the proposed test load below, 95% of normal requests finish within 2 seconds and 95% of report requests within 10 seconds. | Should |

## MoSCoW priorities and constraints

- **Must:** core workflows and data protection. **Should:** filtering and response-time targets improve usability. **Could:** no additional features selected. **Won't:** programme comparison, recommendations, a separate dashboard, mobile-specific UI, and offline use. The Product Owner resolves priorities with the academic office.
- Proposed initial release: one university, online desktop browser, one backend and PostgreSQL. Verify browser workflows in Chromium and Firefox; record versions with results.
- Academic credits measure study load; budget amounts pay course costs. Budget units, pass thresholds, and confirmed-plan amendment rules need stakeholder agreement.
- Proposed performance check: staging, 20 concurrent users, 100 courses, 1,000 enrollments, and 10 minutes of requests (90% normal operations, 10% reports). These are test assumptions, not confirmed capacity limits; record results separately for the two request types.

[Lab 6](../lab6/task6.md) defines validation and calculation rules. [Lab 10](../lab10/task10.md) gives planned checks and acceptance criteria; no implementation or test results are claimed.
