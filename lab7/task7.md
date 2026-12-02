# Lab 7 — Sequence

![Draft validation](sequence-diagram.svg)

**4 class instances and 8 method calls** from [Lab 6](../lab6/class-diagram.puml); the UI actor and returns are not counted.

An authenticated owner adds one available course to an empty draft with a selected specialization. This example course satisfies its core/credit requirements. The new allocation is zero, so validation reports missing funding. The draft stays editable; no enrollment is created. Funding and confirmation are later actions.

[Source](sequence-diagram.puml)
