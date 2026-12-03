# InPlan — Architecture Labs

Students build study plans and track progress; lecturers assign marks; the academic office manages programmes and reports. This repository describes a proposed design, not an implemented application.

| Lab | Content |
| --- | --- |
| [2](lab2/task2.md) | 10 requirements questions |
| [3](lab3/task3.md) | 11 FRs, 4 NFRs, MoSCoW priorities, and constraints |
| [4](lab4/task4.md) | 3 actors, 2 components, 10 use cases |
| [5](lab5/task5.md) | Lifecycle, methodology, and Rockwood questionnaire |
| [6](lab6/task6.md) | 10 classes with attributes, methods, relationships, and parameter directions |
| [7](lab7/task7.md) | 4 class instances and 8 method calls |
| [8](lab8/task8.md) | 3 diagrams with 4 states each |
| [9](lab9/task9.md) | Architecture map and 2 ADRs |
| [10](lab10/task10.md) | Implementation steps, tools, and test acceptance criteria |
| [11](final/InPlan_Architecture_Document.pdf) | Final architecture document, schedule, risks, and maintenance |

Sources sit beside diagram exports. PlantUML 1.2026.10 and Java 17 render the UML; `!pragma layout smetana` avoids a separate Graphviz installation. Lab 9 includes editable draw.io XML.

Final document: [PDF](final/InPlan_Architecture_Document.pdf) · [LaTeX source](final/InPlan_Architecture_Document.tex) · [Overleaf source bundle](final/InPlan_LaTeX_Source.zip). It follows the supplied Safe Crossing example and the 2026 course guidance, with 11 FRs, 4 NFRs, traceability, mock elicitation, deployment, tests, schedule, risks, and maintenance. All implementation checks are planned; pilot figures are assumptions. Appendix A explicitly identifies the missing original instructor brief and reconstructs the available baseline from this repository. Confirm that source before submission. A prototype is not required; documentation and slides are due 4 December 2026. Slides are not included here.

The document is typeset in LaTeX with Latin Modern, centered Roman-numbered sections, automatic contents, and vector diagrams, following the supplied example. All pages are A4; the class diagram uses landscape orientation.

To compile the standalone source bundle, upload `InPlan_LaTeX_Source.zip` to Overleaf and select pdfLaTeX, or install Tectonic and run from `final/`:

```sh
tectonic InPlan_Architecture_Document.tex
```

To regenerate the LaTeX source and figure bundle, install [final/requirements.txt](final/requirements.txt) into a Python virtual environment and run `python final/build_report.py` from the repository root. Add `--tectonic /path/to/tectonic` to compile the PDF as well. [final/content.json](final/content.json) holds the editable report text; figures use the adjacent lab sources/exports and [deployment SVG](final/assets/deployment.svg). Direct edits to the `.tex` file are also supported, but regeneration from JSON overwrites them.

[Course](https://moodle.innopolis.university/course/view.php?id=3704) · [Document guidance](https://moodle.innopolis.university/mod/resource/view.php?id=152625) · [Submission](https://t.me/c/4491311824/334) · [Prototype clarification](https://t.me/c/4491311824/340)
