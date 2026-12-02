# Lab 8 — State Diagrams

Three classes from [Lab 6](../lab6/class-diagram.puml), each with **four main states**. Labels use `event [condition] / action`; the initial dot is not a state.

## StudyPlan

![StudyPlan lifecycle](study-plan.svg)

The owner confirms a draft. Validation either confirms it with its enrollments or returns errors for correction. Checking and Invalid are draft substates; only Draft and Confirmed need stored statuses. Confirmation is atomic, repeated confirmation creates no duplicates, and confirmed plans are read-only.

[Source](study-plan.puml)

## Enrollment

![Enrollment lifecycle](enrollment.svg)

An enrollment starts with plan confirmation. After the course begins, an authorized lecturer assigns or revises a mark. Passing means `mark >= passThreshold`; a correction may change the result. Progress is recalculated from the current mark, so repeating an update does not add credits again.

[Source](enrollment.puml)

## AcademicReport

![AcademicReport lifecycle](academic-report.svg)

An office employee requests a report. Generation succeeds or fails; failure permits retry, and a ready report permits repeated export. Requested and Generating describe preparation before the result exists.

[Source](academic-report.puml)

These are proposed lifecycles, not implemented workflows. Invalid permissions or mark values leave the object unchanged. Objects remain available in their last state, so no destruction state is shown.
