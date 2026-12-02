# Adaptive Open-Ended Examiner (AOE-AZ)

AOE-AZ is a proposed university assessment system for open-ended answers in Azerbaijani. Instructors can use it to give students practice with questions that ask them to explain their reasoning, while reviewing rubric-based feedback and seeing where students may need more practice. Students answer in their own words and receive follow-up questions suited to what they have demonstrated so far.

## Intended exam flow

1. The instructor approves the questions, scoring rubrics, and course material for the assessment.
2. The student submits an open-ended answer in Azerbaijani.
3. The system proposes a score for each rubric criterion, cites supporting passages from the student's answer, and records evidence of understanding or possible misconceptions.
4. The system uses that evidence to update its estimate of the student's knowledge and select a suitable next question.
5. Uncertain assessments go to the instructor for review. The instructor can override the proposed scores. The decision history should link the answer evidence, proposed scores, instructor decisions, knowledge-estimate updates, and question selections so the instructor can trace how the assessment progressed.

## Project status and next decision

This checkout contains the project overview, design and data-handling notes, and directories for future application code and tests. The exam flow is planned. The first university pilot is intended for formative assessment with instructor oversight.

The next design decision is what information one scored answer must provide for instructor review, for updating the estimate of student knowledge, and for selecting the next question. The backend framework, database, model provider, and training strategy are open. See the [design notes](docs/README.md).

## Repository map

| Path | Purpose |
| --- | --- |
| [docs/](docs/) | System design notes and [assessment data guidance](docs/data-handling.md). |
| [app/](app/) | Future application code. |
| [tests/](tests/) | Future verification of assessment behavior. |
| [data/](data/) | Guidance on trackable schemas, synthetic examples, and local private data. |

## Assessment data

Keep real student responses, identifiable records, private teacher annotations, raw exam scans, and credentials outside version control. Use synthetic examples in tests and documentation. Safe schemas and documentation can be tracked. See the [assessment data guidance](docs/data-handling.md) for local handling.
