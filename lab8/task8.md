# Lab 8 — States

Three classes from [Lab 6](../lab6/class-diagram.puml), each with **four states**. Labels are `event [condition] / action`. The initial dot is not counted.

## StudyPlan

![StudyPlan](study-plan.svg)

Only the owner edits/confirms. Confirmation rechecks validity and saves enrollments atomically; repeating it creates no duplicates. Confirmed plans are read-only.

## Enrollment

![Enrollment](enrollment.svg)

Only assigned lecturers enter valid marks. Passing means meeting the university threshold. Corrections change the current result, not the number of earned courses.

## Report

![Report](academic-report.svg)

Only the academic office requests reports. Errors allow retry; ready reports allow repeated export.

Sources: [plan](study-plan.puml), [enrollment](enrollment.puml), [report](academic-report.puml).
