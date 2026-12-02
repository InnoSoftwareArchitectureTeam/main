# Lab 5 — Lifecycle and Methodology

## Choice and reasons

For InPlan, we propose **iterative and incremental development** with **Scrum**. The lifecycle describes how the product grows; Scrum organizes priorities, teamwork, and reviews. These are proposed practices, not a claim that the team has already followed them.

| Project factor | Why the choice fits |
| --- | --- |
| Product type | Students, lecturers, and the academic office need different workflows. Small working increments let each group review its part. |
| Scale | Assume a pilot at one university. One backlog is sufficient; actual user and data volumes remain unknown. |
| Team size | Course teams have up to five members. Members can combine planning, development, testing, and documentation responsibilities. |
| Competence | Experience has not been measured. Assume mixed experience and use peer review and paired work on unfamiliar rules. |
| Business factors | Budget, eligibility, and plan-change rules need academic-office answers. Regular reviews expose misunderstandings early. |
| Artifacts | Keep requirements, UML diagrams, ADRs, and acceptance checks linked by ID. They support both implementation and the project defence. |
| Technology | Browser access and consistent academic records require early integration of interface, backend, and storage. The proposed modular monolith in [Lab 9](../lab9/task9.md) can be developed incrementally. |

## Lifecycle

Each iteration follows the same cycle:

| Stage | Output and condition for moving on |
| --- | --- |
| Clarify | Selected requirement IDs and acceptance examples, reviewed by the Product Owner with the relevant stakeholder or proxy. Unanswered rules stay explicit. |
| Design | Updated diagrams and decisions, checked by another team member for consistency with the requirements. |
| Implement and test | An integrated workflow with review and passing acceptance checks, including access and failure cases. |
| Review | A demonstration to the relevant users or proxy. Record feedback in the backlog and update affected artifacts. |
| Release and maintain | Release only after agreed readiness checks. Defects and rule changes return to the backlog; data changes need migration and recovery checks. |

Proposed increment order:

1. Sign-in and course browsing: FR-01/02 and applicable access controls.
2. Study plans, specialization checks, and budget allocation: FR-03–FR-13.
3. Model programmes, marks, and progress: FR-14–FR-19.
4. Academic reports and release checks: FR-20/21.

An increment may span several Sprints. All Must Have requirements remain in release scope; Should Have and Could Have work follows capacity. Each workflow includes its relevant security and consistency requirements from the start.

Waterfall needs more stable requirements than we currently have. A formal Spiral process would add risk-analysis overhead without evidence of major technical uncertainty. Prototypes may help clarify the interface, but do not replace verified data handling.

## Scrum in practice

Use two-week Sprints, adjusting scope to actual team availability.

- **Product Owner:** one member orders the backlog and obtains academic-rule decisions from stakeholders or records proxy assumptions.
- **Scrum Master:** one member helps coordination and process improvement; this need not be a separate full-time job.
- **Developers:** the team shares implementation, testing, integration, and documentation.

At Sprint Planning, choose a goal and related requirement IDs. Hold a 15-minute Daily Scrum on working days. At the Sprint Review, inspect the increment with stakeholders or a proxy. At the Retrospective, agree one improvement for the next Sprint.

Keep a Product Backlog and Product Goal, a Sprint Backlog and Sprint Goal, and an Increment. A change is **Done** when its acceptance checks pass, another member has reviewed it, it integrates with earlier work, and affected documentation is current. For example, a budget change needs checks at and above the limit, including concurrent edits. A mark change needs an unauthorized-lecturer check.

Scrum supplies coordination; XP practices such as automated testing and continuous integration strengthen implementation. Kanban is a reasonable alternative for maintenance or a team unable to sustain Scrum's events. TSP offers more guidance for inexperienced developers but requires more process training and records. RUP and Microsoft's Synch-and-Stabilize (MSS) would require more tailoring for this small pilot.

## Rockwood questionnaire

The existing pilot assumptions are retained below. This is a **provisional scenario**, not a survey: actual experience, product size, management preferences, and feedback availability need confirmation.

Scores follow Justin Rockwood's *Choose Your Weapon Wisely*, Sections 3.1–3.4 and Appendix A: **1 = weakness, 2 = neutral, 3 = strength**. Add the eleven rows without extra weights. Page numbers are printed pages; add eight for PDF page numbers.

| Question | Assumed answer | RUP | MSS | TSP | XP | Scrum | Page |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Team size | a: fewer than 10 | 1 | 1 | 3 | 3 | 3 | 23 |
| Total developers | a: fewer than 40 | 2 | 2 | 2 | 2 | 2 | 24 |
| Product size | a: small pilot, hundreds to a few thousand lines; not an estimate of the full system | 1 | 1 | 1 | 3 | 3 | 25 |
| Experienced developers | a: below 10%; conservatively assume no confirmed experience matching the paper's definition | 1 | 1 | 3 | 1 | 1 | 26 |
| Hacker sentiment | b: plan enough before coding | 2 | 2 | 1 | 2 | 2 | 27 |
| Management style | a: team chooses details within broad goals | 2 | 3 | 1 | 3 | 3 | 28 |
| Organization-wide process | b: somewhat important | 2 | 2 | 2 | 2 | 2 | 29 |
| Process adoption | b: reasonably mature process is enough | 2 | 2 | 2 | 2 | 2 | 30 |
| Product type | d: non-critical educational pilot, not a live university dependency | 2 | 2 | 2 | 2 | 2 | 31 |
| Requirements stability | a: changing as academic rules are clarified | 2 | 2 | 2 | 3 | 3 | 32 |
| Traceability | b: somewhat important; link requirements to acceptance evidence | 2 | 2 | 2 | 1 | 1 | 33 |
| **Total** | | **19** | **20** | **21** | **24** | **24** | |

**XP and Scrum tie at 24.** We choose Scrum for priorities and scheduled feedback, with XP engineering practices. The table does not identify a unique winner. Its low experience and traceability scores make reviews and requirement links especially important.

If product size and management style both change to answer b, totals become RUP 21, MSS 21, TSP 23, XP 22, Scrum 22. TSP then leads. This sensitivity is why the assumptions need validation. The paper's historical scores are an assignment tool, not a current benchmark of process effectiveness.

## Sources

- Justin Rockwood, [Choose Your Weapon Wisely — course copy](https://moodle.innopolis.university/mod/resource/view.php?id=152637), Sections 3.1–3.4 and Appendix A.
- Ken Schwaber and Jeff Sutherland, [The Scrum Guide, November 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf).
- Gerald, [course team-size announcement, 7 September 2026](https://t.me/c/4491311824/220).
