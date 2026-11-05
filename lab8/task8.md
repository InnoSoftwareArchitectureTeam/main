# Lab 8 — UML State Diagrams

Three simple state diagrams for classes from the [Lab 6 class diagram](../lab6/class-diagram.puml).
Each diagram has four main states. Arrow labels use `event [condition] / action`.
The initial dot is not counted as a state.

## 1. StudyPlan

![StudyPlan state diagram](study-plan.svg)

The owner confirms a draft. A valid plan is saved with its enrollments; an invalid plan can be edited and checked again.
Validation uses the rules from [Lab 6](../lab6/task6.md): specialization, core courses, credits, course availability, and funding. Missing prerequisites produce warnings.
Checking and Invalid refine the draft lifecycle; the stored status remains DRAFT until confirmation. Confirmed plans stay read-only, and repeated confirmation creates no duplicate enrollments.

[PlantUML source](study-plan.puml)

## 2. Enrollment

![Enrollment state diagram](enrollment.svg)

A confirmed plan creates an enrollment. Study begins when the course starts, then the lecturer assigns a passing or failing mark.
A corrected mark can move the enrollment between Passed and Failed. Every mark assignment or revision requires an authorized lecturer and a valid mark value; otherwise nothing changes.
Passing means `mark >= passThreshold`. Earned credits are calculated from the current mark, rather than added again on each transition.

[PlantUML source](enrollment.puml)

## 3. AcademicReport

![AcademicReport state diagram](academic-report.svg)

An academic office employee requests a report by field or specialization. Generation produces a ready report or an error.
Failed generation can be retried; a ready report can be exported repeatedly.

[PlantUML source](academic-report.puml)

These are proposed behavioral refinements, not implemented workflows. For this lab, Enrollment distinguishes registration from the start of study; AcademicReport includes its preparation lifecycle before results are available. No new persisted status fields are required by these diagrams. Objects remain available in their last state, so no destruction/final state is shown.
