# Adaptive Open-Ended Examiner (AOE-AZ)

![★ UNEC research grant winner · 30,000 AZN](docs/assets/unec-grant.svg)

Azerbaijan State University of Economics (UNEC) awarded AOE-AZ a **30,000 AZN internal research grant** to study how instructors can assess answers that students write in their own words in Azerbaijani. The first paper is in preparation.

## Which three answers should an instructor review?

An instructor has time to revisit just three of sixteen answers to the same question. AOE-AZ asks whether the evidence behind a proposed grade can help the instructor find the answers most likely to have been misgraded.

![Sixteen answer sheets in a four-by-four grid. Three have a hatched outline to illustrate the review budget.](docs/assets/review-budget.svg)

*Three places are available for review. The marked sheets illustrate the budget. Their positions are arbitrary.*

<a name="run-the-scored-answer-example"></a>

## Why did one point change?

> Suyun bir hissəsi qaz halına keçib havaya qarışır.
>
> *“Some of the water turns into a gas and mixes with the air.”*

The student describes a change of state. The rubric also asks **where evaporation happens**. Since the answer omits the surface, the instructor revises the water criterion from **2/2 to 1/2**. The total for the whole answer falls from **2/5 to 1/5**.

![The answer describes water turning into gas but omits the surface. Instructor review changes the criterion score from 2/2 to 1/2 and the total from 2/5 to 1/5.](docs/assets/evaporation-review.svg)

Run the example from the repository root with Python 3.10 or later. It uses a synthetic Azerbaijani answer and a fixed initial score. The output preserves the original proposal alongside the instructor’s correction and the passage that motivated it.

```sh
python -X utf8 -B -m app.scored_answer_example
```

[Example source](app/scored_answer_example.py) · [Scoring and review tests](tests/test_scored_answer.py)

## First paper · Study in progress

**At a fixed review budget, does selecting answers using rubric criteria and quotations from the answer catch more serious grading errors than random selection or ranking by the model’s own estimate of risk?**

| Pilot design | Current status |
| --- | --- |
| Answers | 32 existing answers across two questions, 16 per question. An instructor has approved both rubrics. |
| Review budget | Each selection method can refer 3 answers per question, for 6 reviews in total. |
| Serious grading error | The initial score differs from an independent expert’s score by at least 2 points in either direction on the pilot’s 10-point scale. |
| Next milestone | Independent expert grading of all 32 answers is pending. Grading the full set will let us count both the errors each method catches and the ones it misses. |

The wider project also studies how evidence of a student’s understanding could guide the choice of the next question.

## Assessment data

Public examples use synthetic answers. Real student responses, exam scans, identifying details and private review notes belong in access-controlled, university-approved storage. [Data-handling guidance](docs/data-handling.md) · [Original Azerbaijani overview](https://github.com/celalthedon/aoe-az/blob/e50fc57c3094b3e046cd29e8794d47b70dda2f44/README.md)

## Copyright and permissions

All rights reserved. For reuse of the original code, text or illustrations, see the [copyright and permissions notice](LICENSE.md).
