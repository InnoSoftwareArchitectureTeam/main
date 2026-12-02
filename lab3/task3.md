# Lab 3 — Requirements

## Purpose and scope

InPlan supports individual study plans, specialization progress, and course-budget allocation. Students manage their plans and view marks. Lecturers assign marks. The academic office maintains model programmes and generates reports.

Academic credits measure study load. A **credit budget** pays course costs in a common budget unit; it is separate from academic credits. The unit and university limits need confirmation.

The tables preserve the project's requirement IDs. The source questions are in [Lab 2](../lab2/task2.md); they identify what to validate, not completed interviews. No mock or real stakeholder answers are claimed.

**MoSCoW:** Must Have = required for the first release; Should Have = useful if capacity permits; Could Have = optional; Won't Have = excluded. Core planning, access control, and academic records take priority over convenience features. The proposed Product Owner resolves conflicts with the academic office and records changes.

## Functional requirements

| ID | Required behavior | Priority |
| --- | --- | --- |
| FR-01 | Students can browse available courses. | Must Have |
| FR-02 | Course details show requirements, academic credits, field, and cost. | Must Have |
| FR-03 | Students can add courses to their plans. | Must Have |
| FR-04 | Students can remove courses from editable plans. | Must Have |
| FR-05 | Students can select a specialization. | Must Have |
| FR-06 | Students can see its required core courses. | Must Have |
| FR-07 | The system calculates a plan's academic credits. | Must Have |
| FR-08 | The system checks the plan against specialization requirements. | Must Have |
| FR-09 | Students see which core courses are missing. | Must Have |
| FR-10 | Students see any shortfall in required academic credits. | Must Have |
| FR-11 | Students can allocate their budget to selected courses. | Must Have |
| FR-12 | The system calculates the total cost of selected courses. | Must Have |
| FR-13 | An allocation exceeding the student's budget is rejected. | Must Have |
| FR-14 | Academic office employees can create model study programmes. | Must Have |
| FR-15 | They can define the courses in each model programme. | Must Have |
| FR-16 | Lecturers can assign marks for courses they teach. | Must Have |
| FR-17 | Students can view their marks. | Must Have |
| FR-18 | Students can view their academic progress. | Must Have |
| FR-19 | The system calculates progress toward a specialization. | Must Have |
| FR-20 | The academic office can report performance by field of study. | Must Have |
| FR-21 | The academic office can report performance by specialization. | Must Have |
| FR-22 | Students can see the credits still needed for a specialization. | Should Have |
| FR-23 | Students receive a warning for unmet course prerequisites. | Should Have |
| FR-24 | Students can compare their plan with a model programme. | Should Have |
| FR-25 | Students can filter courses by field, credits, and specialization. | Should Have |
| FR-26 | The system can suggest courses that meet missing requirements. | Could Have |
| FR-27 | A dashboard can combine progress, budget use, and remaining credits. | Could Have |
| FR-28 | Automatic enrollment without student confirmation is excluded. | Won't Have |

## Non-functional requirements

| ID | Required quality or constraint | Priority |
| --- | --- | --- |
| NFR-01 | Personal academic data requires authentication. | Must Have |
| NFR-02 | Access is controlled by student, lecturer, and academic-office roles. | Must Have |
| NFR-03 | Students can change only their own plans. | Must Have |
| NFR-04 | Lecturers can change marks only for their assigned courses. | Must Have |
| NFR-05 | Programme management and academic reporting require the office role. | Must Have |
| NFR-06 | Unauthorized requests cannot read or change protected data. | Must Have |
| NFR-07 | Course, credit, budget, and specialization data is validated before saving. | Must Have |
| NFR-08 | Plans, credits, costs, and specialization checks remain consistent after updates. | Must Have |
| NFR-09 | Confirmed plans and marks survive a normal application restart. | Must Have |
| NFR-10 | Critical plan and mark changes are recorded in an audit history. | Should Have |
| NFR-11 | Normal operations should finish within 2 seconds under the agreed workload. | Should Have |
| NFR-12 | Academic reports should finish within 10 seconds under that workload. | Should Have |
| NFR-13 | Students and staff can work concurrently without conflicting updates corrupting data. | Should Have |
| NFR-14 | Validation errors identify the violated rule. | Should Have |
| NFR-15 | The interface works in modern desktop browsers. | Should Have |
| NFR-16 | Identity, study planning, and academic reporting have separate responsibilities. | Should Have |
| NFR-17 | Academic-rule changes do not require changes to unrelated features. | Should Have |
| NFR-18 | The interface can support tablets and mobile devices. | Could Have |
| NFR-19 | Notifications can remind students about incomplete plans. | Could Have |
| NFR-20 | Offline operation is excluded from the first release. | Won't Have |

## Architectural constraints and open decisions

| ID | Constraint | Source and status |
| --- | --- | --- |
| C-01 | Use an online browser interface; no offline mode. | NFR-15/20, proposed baseline. |
| C-02 | Keep academic credits separate from budget amounts. | FR-07/11/12; budget unit and limits await Q4. |
| C-03 | Restrict changes by role, plan ownership, and lecturer assignment. | NFR-01–NFR-06; validate with Q13. |
| C-04 | Preserve academic records and prevent partial or over-budget updates. | NFR-07–NFR-09; validate recovery expectations with Q14. |

A single-university pilot is a planning assumption. Capacity, launch location, eligibility, language, budget, and post-confirmation changes still need stakeholder answers. The backend and database choices are proposals in [Lab 9](../lab9/task9.md), not customer-imposed constraints.

## Traceability and acceptance examples

These are proposed checks, not executed tests. Use an isolated test environment with synthetic student, lecturer, course, and mark records.

| Source questions | Requirements | Design | Example check |
| --- | --- | --- | --- |
| Q2, Q7, Q8 | FR-01–FR-04, FR-25 | Student, Course, StudyPlan | Add an available course and remove it; totals change once. Reject a duplicate course. |
| Q5, Q9 | FR-05–FR-10, FR-19, FR-22/23 | Specialization, StudyPlan, AcademicProgress | A complete plan passes; missing core courses and credit shortfalls are listed. Unmet prerequisites produce warnings. |
| Q4, Q8 | FR-11–FR-13, NFR-07/08 | CreditBudget, PlanItem | Accept allocation at the limit; reject an amount above it without changing either record. Concurrent allocations cannot overspend. |
| Q2, Q10, Q11 | FR-14–FR-18, FR-20/21, FR-24 | ModelStudyProgramme, Enrollment, Mark, AcademicReport | Save a programme and mark; compare progress and reports with a hand-calculated fixture. Ungraded records do not become zero marks. |
| Q13 | NFR-01–NFR-06 | User and role classes | Deny anonymous access, editing another student's plan, and grading an unassigned course. |
| Q14 | NFR-09/10 | PostgreSQL and audit history | Restart after a committed update; the record remains. Check the actor, time, and change in the audit record. |
| Q12, Q14 | NFR-11–NFR-15 | Backend and browser | Agree data volume, concurrency, measurement statistic, and browser versions before measuring the 2-second/10-second targets. These targets are not yet verified. |

[Lab 6](../lab6/task6.md) defines the class responsibilities and remaining rule assumptions. Optional recommendations and the combined dashboard remain outside its core model.
