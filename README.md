# InPlan — Software Architecture Labs

InPlan helps students create individual study plans, allocate a course budget, and track specialization progress. Lecturers assign marks; the academic office manages model programmes and academic reports.

This repository contains the design work for **Labs 2–9**. It describes a proposed system; it does not contain an application implementation or executed application tests.

## Labs

| Lab | Artifact | Main coverage |
| --- | --- | --- |
| [2](lab2/task2.md) | Requirements questions | 14 questions across goals, constraints, functionality, and quality. |
| [3](lab3/task3.md) | Requirements | Stable FR/NFR IDs, MoSCoW priorities, architectural constraints, and acceptance examples. |
| [4](lab4/task4.md) | Use cases | 4 actors, 3 components, 15 use cases; association, include, extend, and generalization. |
| [5](lab5/task5.md) | Lifecycle and methodology | Iterative development, Scrum, project-specific reasons, and the Rockwood questionnaire. |
| [6](lab6/task6.md) | Class diagram | 16 classes, attributes/operations, visibility, five relationship types, multiplicities, and parameter directions. |
| [7](lab7/task7.md) | Sequence diagram | Six modeled classes and nine method calls. |
| [8](lab8/task8.md) | State diagrams | Three diagrams with four main states each, conditions, actions, and recurring transitions. |
| [9](lab9/task9.md) | Architecture and ADRs | A map with a legend and two decisions linked to requirements. |

## Shared decisions

- One browser interface, one modular backend, and one PostgreSQL database.
- Academic credits and the course budget are different units.
- Draft plans may be incomplete; confirmation checks all required rules and creates enrollments atomically.
- Earned credits come from passed courses. Specialization completion also requires all core courses.
- Unconfirmed rules and capacity figures remain assumptions. Acceptance examples are planned checks, not test results.

## Final document handoff

The existing labs supply requirements and design material. The final document still needs the original project brief, elicitation records clearly labeled as real or mock, confirmed constraints, a deployment view, an implementation/test plan, dated milestones and owners, and risk/maintenance plans. The repository currently has no Lab 10 or Lab 11 submission. These are remaining deliverables, not requirements that can be removed by shortening Labs 2–9.

According to the course announcements, the final submission contains documentation and presentation slides, submitted by one team member by **4 December 2026**. A prototype is not required for the **9–10 December** defence; all members must attend, with six minutes for the presentation and four for questions. The document outline is guidance: coverage, justified decisions, and consistency matter more than matching its headings.

Sources: [course](https://moodle.innopolis.university/course/view.php?id=3704), [final-document guidance](https://moodle.innopolis.university/mod/resource/view.php?id=152625), [submission instructions](https://t.me/c/4491311824/334), [defence format](https://t.me/c/4491311824/330), [prototype clarification](https://t.me/c/4491311824/340).

## Diagram sources

PlantUML sources are stored beside their SVG/PNG/PDF exports; Lab 9 also has an editable draw.io map. Keep exports in sync when changing a source.

The diagrams were rendered with PlantUML 1.2026.10 and Java 17. Smetana is enabled in the class, use-case, and state sources, so a separate Graphviz installation is unnecessary. From the repository root:

```bash
java -Djava.awt.headless=true -jar /path/to/plantuml.jar -tsvg lab4/use-cases.puml lab6/class-diagram.puml lab7/sequence-diagram.puml lab8/*.puml
java -Djava.awt.headless=true -jar /path/to/plantuml.jar -tpng lab4/use-cases.puml lab7/sequence-diagram.puml
java -Djava.awt.headless=true -jar /path/to/plantuml.jar -tpdf lab6/class-diagram.puml
cp lab4/use-cases.png lab4/image.png
```
