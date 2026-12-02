"""Synthetic Azerbaijani assessment and fixed scorer proposal."""

from app.scored_answer import (
    Criterion,
    CriterionCorrection,
    CriterionScore,
    InstructorReview,
    Observation,
    ObservationKind,
    Rubric,
    ScoredAnswer,
)

QUESTION = (
    "Eyni temperaturda eyni miqdarda duzlu suyu biri enli, digəri dar olan iki "
    "açıq qaba tökürük. Su buxarlanarkən suya və həll olmuş duza nə baş verir? "
    "Suyun haradan buxarlandığını və hansı qabda daha tez buxarlanacağını izah edin."
)
ANSWER_TEXT = (
    "Suyun bir hissəsi qaz halına keçib havaya qarışır. "
    "Duz da su ilə birlikdə buxarlanır."
)
WATER_PASSAGE = "Suyun bir hissəsi qaz halına keçib havaya qarışır."
SALT_PASSAGE = "Duz da su ilə birlikdə buxarlanır."

RUBRIC = Rubric(
    id="evaporation",
    version="1",
    criteria=(
        Criterion("water", "Suyun səthdən qaz halına keçdiyini izah edir.", 2),
        Criterion("salt", "Həll olmuş duzun qabda qaldığını bildirir.", 1),
        Criterion("surface-area", "Enli qabda böyük səthə görə suyun daha tez buxarlandığını izah edir.", 2),
    ),
)

SCORER_PROPOSAL_FIXTURE = (
    CriterionScore(
        "water",
        2,
        "Suyun qaz halına keçməsi səthdən buxarlanmanın tam izahı kimi qəbul edilib.",
        Observation(ObservationKind.DEMONSTRATED, WATER_PASSAGE),
    ),
    CriterionScore(
        "salt",
        0,
        "Cavabda duzun su ilə birlikdə buxarlandığı deyilir.",
        Observation(ObservationKind.CONTRADICTED, SALT_PASSAGE),
    ),
    CriterionScore(
        "surface-area",
        0,
        "Qabların eni və buxarlanma sürəti müqayisə edilməyib.",
        Observation(ObservationKind.INSUFFICIENT),
    ),
)

SYNTHETIC_ANSWER = ScoredAnswer(
    question_id="synthetic-evaporation-question",
    answer_id="synthetic-evaporation-answer",
    answer_text=ANSWER_TEXT,
    rubric=RUBRIC,
    proposal=SCORER_PROPOSAL_FIXTURE,
)

INSTRUCTOR_REVIEW = InstructorReview(
    reason="Suyun buxarlanmasına verilən bal rubrikin tələblərinə uyğunlaşdırılıb.",
    corrections=(
        CriterionCorrection(
            criterion_id="water",
            reason="Qaz halına keçid göstərilib, amma buxarlanmanın səthdə getdiyi izah edilməyib.",
            points=1,
            observation=Observation(ObservationKind.INSUFFICIENT, WATER_PASSAGE),
        ),
    ),
)


def print_score(criterion: Criterion, score: CriterionScore) -> None:
    print(f"  {criterion.id}: {score.points}/{criterion.max_points} — {criterion.description}")
    print(f"    Reason: {score.reason}")
    print(f"    Observation: {score.observation.kind.value}")
    passage = score.observation.passage
    print(f"    Answer evidence: {passage!r}" if passage is not None else "    Answer evidence: no quotation")


def main() -> None:
    pending = SYNTHETIC_ANSWER
    reviewed = pending.with_review(INSTRUCTOR_REVIEW)
    max_total = sum(criterion.max_points for criterion in pending.rubric.criteria)
    criteria = {criterion.id: criterion for criterion in pending.rubric.criteria}
    print(f"Question {pending.question_id}: {QUESTION}")
    print(f"Answer {pending.answer_id}: {pending.answer_text}")
    print(f"Rubric: {pending.rubric.id}, version {pending.rubric.version}")
    print(f"\nScorer proposal fixture ({pending.status})")
    for score in pending.proposal:
        print_score(criteria[score.criterion_id], score)
    print(f"Proposed total: {pending.proposed_total}/{max_total}")

    print(f"\nInstructor decision: {INSTRUCTOR_REVIEW.decision} ({reviewed.status})")
    print(f"Review reason: {INSTRUCTOR_REVIEW.reason}")
    print("Effective criterion scores and observations")
    for score in reviewed.effective_scores:
        print_score(criteria[score.criterion_id], score)
    print(f"Effective total: {reviewed.effective_total}/{max_total}")


if __name__ == "__main__":
    main()
