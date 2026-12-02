# Lab 4 — Use Case Diagram

![InPlan use cases](image.png)

Students build plans and track progress; lecturers assign marks; the academic office manages model programmes and reports. All three roles inherit common authentication behavior from `User`.

The diagram has **4 actors, 3 components, and 15 use cases**. It groups related calculations inside plan validation instead of showing every calculation as a separate user goal.

- **Association:** an actor participates in a use case.
- **Include:** confirming a plan always validates it.
- **Extend:** a student may filter the catalogue while browsing it.
- **Generalization:** student, lecturer, and office employee specialize `User`.

Plan validation checks credits, required courses, availability, and funding; missing prerequisites produce warnings. Draft editing remains possible before all completion checks pass. Enrollment requires explicit confirmation.

The diagram covers [Lab 3](../lab3/task3.md) core behavior. Course details are part of browsing; budget allocation is part of editing a plan; both report groupings are options of academic reporting. Optional recommendations and a combined dashboard are omitted.

[Editable PlantUML source](use-cases.puml) · [SVG](use-cases.svg)
