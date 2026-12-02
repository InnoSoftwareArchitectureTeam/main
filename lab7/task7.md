# Lab 7 — Sequence Diagram

![Viewing specialization progress](sequence-diagram.svg)

An authenticated student views specialization progress. This example has one passed course accepted by the specialization; other histories and error paths are outside the scenario.

The sequence uses **six classes and nine method calls** from [Lab 6](../lab6/class-diagram.puml). Returns and object creation are not counted as calls.

1. Student requests a progress calculation.
2. ProgressService checks course eligibility and earned credits; Enrollment checks the Mark.
3. The service finds missing core courses and creates AcademicProgress.
4. The interface displays remaining credits, percentage, and completion status.

Use the enrollment's credit snapshot. Completion requires both enough credits and all core courses (`isComplete(true)`). This is a proposed interaction, not a trace from running software.

[PlantUML](sequence-diagram.puml) · [SVG](sequence-diagram.svg) · [PNG](sequence-diagram.png)
