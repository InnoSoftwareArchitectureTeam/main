# Lab 3 — Requirements

InPlan lets students manage study plans and lets staff manage academic records. **Academic credits** measure study load; the **course budget** pays course costs. They are separate units.

These proposals come from the project scope and [Lab 2 questions](../lab2/task2.md). MoSCoW priorities mean: **Must** = required, **Should** = useful, **Could** = optional, **Won't** = excluded from this release. The Product Owner resolves priorities with the academic office.

## Functional requirements

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-01 | Students can browse courses with prerequisites, credits, field, and cost. | Must |
| FR-02 | Students can add courses to a draft plan. | Must |
| FR-03 | Students can remove courses from a draft plan. | Must |
| FR-04 | Students can choose a specialization. | Must |
| FR-05 | Students can see the specialization’s required core courses. | Must |
| FR-06 | Plan validation lists missing core courses, credit shortfalls, and prerequisite warnings. | Must |
| FR-07 | Students can see the total academic credits in a plan. | Must |
| FR-08 | Students can see the total cost of selected courses. | Must |
| FR-09 | Students can allocate their course budget without exceeding its limit. | Must |
| FR-10 | The academic office can create model programmes. | Must |
| FR-11 | The academic office can change the courses in a model programme. | Must |
| FR-12 | Lecturers can record or correct marks for their courses. | Must |
| FR-13 | Students can view their marks. | Must |
| FR-14 | Students can see specialization progress and remaining credits. | Must |
| FR-15 | The academic office can generate performance reports by field or specialization. | Must |
| FR-16 | Students can filter courses by field, credits, and specialization. | Should |
| FR-17 | Students can compare their plan with a model programme. | Should |
| FR-18 | The system can suggest courses that meet missing requirements. | Could |
| FR-19 | A dashboard can combine progress and budget information. | Could |
| FR-20 | Enrollment without student confirmation is excluded. | Won’t |

## Non-functional requirements

| ID | Requirement | Priority |
| --- | --- | --- |
| NFR-01 | Require authentication; students edit only their own plans, lecturers grade only assigned courses, and office functions require the office role. | Must |
| NFR-02 | Reject invalid data and over-budget changes; save related updates together, including during concurrent edits. | Must |
| NFR-03 | Confirmed plans and marks survive an application restart. | Must |
| NFR-04 | Target 2 seconds for normal operations and 10 seconds for reports under an agreed workload. | Should |
| NFR-05 | Support modern desktop browsers. | Should |
| NFR-06 | Keep identity, planning, and reporting responsibilities separate so rule changes stay local. | Should |
| NFR-07 | Record who changed plans or marks, when, and what changed. | Should |
| NFR-08 | Support mobile devices and tablets. | Could |
| NFR-09 | Notify students about incomplete plans. | Could |
| NFR-10 | Offline operation is excluded. | Won't |

## Constraints

- Online browser access; no offline mode (NFR-05/10).
- Academic credits and budget amounts use different units (FR-07–FR-09).
- Role restrictions and consistent records constrain all components (NFR-01–NFR-03).
- One university is a pilot assumption. Capacity, budget units, pass thresholds, language, and plan-change rules need stakeholder answers. PostgreSQL and a modular backend are proposed choices, not customer constraints.

## Acceptance examples

These are planned checks using synthetic data, not completed tests.

| Check | Expected result |
| --- | --- |
| Add/remove a course; validate an incomplete plan | Totals update once; missing courses/credits are listed. |
| Allocate at the budget limit, then above it | Accept the first change; reject the second without partial updates. |
| Edit another student's plan or grade an unassigned course | Access denied. |
| Record a mark and generate progress/report | Results match hand-calculated data; ungraded courses are not zero marks. |
| Restart after a committed update | Confirmed records remain. |

Before checking NFR-04/05, agree data volume, concurrency, timing statistic, and browser versions. [Lab 6](../lab6/task6.md) maps the behavior to classes; [Lab 9](../lab9/task9.md) records architecture choices.
