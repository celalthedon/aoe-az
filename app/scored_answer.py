"""A rubric-scored answer with an optional instructor decision."""

from dataclasses import dataclass, replace
from enum import Enum
from math import isfinite


class ObservationKind(Enum):
    DEMONSTRATED = "demonstrated understanding"
    CONTRADICTED = "explicitly contradicted concept"
    INSUFFICIENT = "insufficient evidence"


@dataclass(frozen=True)
class Observation:
    kind: ObservationKind
    passage: str | None = None


@dataclass(frozen=True)
class Criterion:
    id: str
    description: str
    max_points: int


@dataclass(frozen=True)
class Rubric:
    id: str
    version: str
    criteria: tuple[Criterion, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "criteria", tuple(self.criteria))
        ids = {criterion.id for criterion in self.criteria}
        if not self.id.strip() or not self.version.strip():
            raise ValueError("Rubric ID and version are required")
        if not ids or len(ids) != len(self.criteria) or any(not criterion_id.strip() for criterion_id in ids):
            raise ValueError("A rubric needs nonempty, unique criterion IDs")
        for criterion in self.criteria:
            if type(criterion.max_points) is not int or criterion.max_points <= 0:
                raise ValueError(f"{criterion.id}: max points must be a positive integer")


@dataclass(frozen=True)
class CriterionScore:
    criterion_id: str
    points: int | float
    reason: str
    observation: Observation


@dataclass(frozen=True)
class CriterionCorrection:
    criterion_id: str
    reason: str
    points: int | float | None = None
    observation: Observation | None = None


@dataclass(frozen=True)
class InstructorReview:
    reason: str
    corrections: tuple[CriterionCorrection, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "corrections", tuple(self.corrections))
        if not self.reason.strip():
            raise ValueError("An instructor review needs a reason")
        if any(
            correction.points is None and correction.observation is None
            for correction in self.corrections
        ):
            raise ValueError("A correction needs points or an observation")

    @property
    def decision(self) -> str:
        return "corrected" if self.corrections else "confirmed"


@dataclass(frozen=True)
class ScoredAnswer:
    question_id: str
    answer_id: str
    answer_text: str
    rubric: Rubric
    proposal: tuple[CriterionScore, ...]
    review: InstructorReview | None = None

    def __post_init__(self) -> None:
        if not self.question_id.strip() or not self.answer_id.strip():
            raise ValueError("Question ID and answer ID are required")
        object.__setattr__(self, "proposal", tuple(self.proposal))
        criteria = {criterion.id: criterion for criterion in self.rubric.criteria}
        seen = set()
        for score in self.proposal:
            if score.criterion_id not in criteria:
                raise ValueError(f"Unknown criterion: {score.criterion_id}")
            if score.criterion_id in seen:
                raise ValueError(f"Duplicate criterion: {score.criterion_id}")
            seen.add(score.criterion_id)
            self._validate_score(score, criteria[score.criterion_id])

        if missing := criteria.keys() - seen:
            raise ValueError(f"Missing criteria: {', '.join(sorted(missing))}")

        if self.review is not None:
            corrected = set()
            for correction in self.review.corrections:
                criterion_id = correction.criterion_id
                if criterion_id not in criteria:
                    raise ValueError(f"Unknown correction criterion: {criterion_id}")
                if criterion_id in corrected:
                    raise ValueError(f"Duplicate correction criterion: {criterion_id}")
                corrected.add(criterion_id)
            for score in self.effective_scores:
                self._validate_score(score, criteria[score.criterion_id])

    def _validate_score(self, score: CriterionScore, criterion: Criterion) -> None:
        points = score.points
        if type(points) not in (int, float) or (
            isinstance(points, float) and not isfinite(points)
        ):
            raise ValueError(f"{criterion.id}: points must be a finite number")
        if not 0 <= points <= criterion.max_points:
            raise ValueError(f"{criterion.id}: points out of range")
        if not score.reason.strip():
            raise ValueError(f"{criterion.id}: a reason is required")

        observation = score.observation
        if not isinstance(observation.kind, ObservationKind):
            raise ValueError(f"{criterion.id}: unknown observation kind")
        passage = observation.passage
        if passage is None:
            if observation.kind is not ObservationKind.INSUFFICIENT:
                raise ValueError(f"{criterion.id}: observation requires an exact passage")
        elif not passage.strip() or passage not in self.answer_text:
            raise ValueError(f"{criterion.id}: passage is not present in the answer")

    def with_review(self, review: InstructorReview) -> "ScoredAnswer":
        if self.review is not None:
            raise ValueError("This answer already has an instructor review")
        return replace(self, review=review)

    @property
    def status(self) -> str:
        return "pending" if self.review is None else "reviewed"

    @property
    def effective_scores(self) -> tuple[CriterionScore, ...]:
        if self.review is None or not self.review.corrections:
            return self.proposal

        corrections = {
            correction.criterion_id: correction for correction in self.review.corrections
        }
        scores = []
        for score in self.proposal:
            correction = corrections.get(score.criterion_id)
            if correction is not None:
                score = replace(
                    score,
                    points=score.points if correction.points is None else correction.points,
                    reason=correction.reason,
                    observation=(
                        score.observation if correction.observation is None
                        else correction.observation
                    ),
                )
            scores.append(score)
        return tuple(scores)

    @property
    def proposed_total(self) -> int | float:
        return sum(score.points for score in self.proposal)

    @property
    def effective_total(self) -> int | float:
        return sum(score.points for score in self.effective_scores)
