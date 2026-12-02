from dataclasses import replace
import unittest

from app.scored_answer import CriterionCorrection, InstructorReview, Observation, ObservationKind
from app.scored_answer_example import INSTRUCTOR_REVIEW, SALT_PASSAGE, SYNTHETIC_ANSWER


class ScoredAnswerTests(unittest.TestCase):
    def setUp(self):
        self.answer = SYNTHETIC_ANSWER
        self.water, self.salt, self.surface_area = self.answer.proposal

    def test_pending_answer_exposes_the_proposed_scores_and_total(self):
        self.assertEqual(self.answer.status, "pending")
        self.assertEqual(self.answer.rubric.version, "1")
        self.assertEqual(self.answer.effective_scores, self.answer.proposal)
        self.assertEqual(self.answer.proposed_total, 2)
        self.assertEqual(self.answer.effective_total, 2)

    def test_instructor_can_confirm_the_proposal(self):
        review = InstructorReview(reason="The proposal follows the rubric.")
        confirmed = self.answer.with_review(review)
        self.assertEqual(confirmed.status, "reviewed")
        self.assertEqual(confirmed.review.decision, "confirmed")
        self.assertEqual(confirmed.effective_scores, self.answer.proposal)
        self.assertEqual(confirmed.effective_total, self.answer.proposed_total)
        with self.assertRaisesRegex(ValueError, "already has an instructor review"):
            confirmed.with_review(INSTRUCTOR_REVIEW)

    def test_instructor_correction_preserves_proposal_and_updates_effective_result(self):
        reviewed = self.answer.with_review(INSTRUCTOR_REVIEW)
        corrected_water, effective_salt, effective_surface_area = reviewed.effective_scores

        self.assertEqual(reviewed.status, "reviewed")
        self.assertEqual(reviewed.review.decision, "corrected")
        self.assertEqual(reviewed.proposal, self.answer.proposal)
        self.assertEqual(reviewed.proposal[0].points, 2)
        self.assertIs(reviewed.proposal[0].observation.kind, ObservationKind.DEMONSTRATED)
        self.assertEqual(reviewed.proposed_total, 2)
        self.assertEqual(self.answer.status, "pending")

        self.assertEqual(corrected_water.points, 1)
        self.assertIs(corrected_water.observation.kind, ObservationKind.INSUFFICIENT)
        self.assertEqual(corrected_water.observation.passage, self.water.observation.passage)
        self.assertEqual(corrected_water.reason, reviewed.review.corrections[0].reason)
        self.assertEqual(effective_salt, self.salt)
        self.assertEqual(effective_surface_area, self.surface_area)
        self.assertEqual(reviewed.effective_total, 1)

    def test_omitted_explanation_does_not_become_a_misconception(self):
        reviewed = self.answer.with_review(INSTRUCTOR_REVIEW)
        for scores in (reviewed.proposal, reviewed.effective_scores):
            by_id = {score.criterion_id: score for score in scores}
            self.assertIs(by_id["surface-area"].observation.kind, ObservationKind.INSUFFICIENT)
            self.assertIsNone(by_id["surface-area"].observation.passage)
            self.assertIs(by_id["salt"].observation.kind, ObservationKind.CONTRADICTED)
            self.assertEqual(by_id["salt"].observation.passage, SALT_PASSAGE)

    def test_rejects_incomplete_duplicate_and_unknown_criteria(self):
        cases = (
            ("Missing criteria", (self.water, self.salt)),
            ("Duplicate criterion", self.answer.proposal + (self.salt,)),
            ("Unknown criterion", (replace(self.water, criterion_id="unknown"), self.salt, self.surface_area)),
        )
        for message, proposal in cases:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                replace(self.answer, proposal=proposal)

    def test_rejects_invalid_points_in_proposals_and_reviews(self):
        cases = (
            (float("nan"), "finite number"),
            (float("inf"), "finite number"),
            (float("-inf"), "finite number"),
            (True, "finite number"),
            (-0.5, "out of range"),
            (2.5, "out of range"),
        )
        for points, message in cases:
            with self.subTest(points=points):
                proposal = (replace(self.water, points=points), self.salt, self.surface_area)
                review = InstructorReview("Check the points.", (CriterionCorrection("water", "Rescore.", points),))
                with self.assertRaisesRegex(ValueError, message):
                    replace(self.answer, proposal=proposal)
                with self.assertRaisesRegex(ValueError, message):
                    self.answer.with_review(review)

    def test_rejects_missing_and_inexact_evidence(self):
        cases = (
            (Observation(ObservationKind.DEMONSTRATED), "requires an exact passage"),
            (Observation(ObservationKind.CONTRADICTED), "requires an exact passage"),
            (Observation(ObservationKind.CONTRADICTED, SALT_PASSAGE.lower()), "passage is not present"),
            (Observation(ObservationKind.INSUFFICIENT, ""), "passage is not present"),
        )
        for observation, message in cases:
            with self.subTest(observation=observation):
                proposal = (self.water, replace(self.salt, observation=observation), self.surface_area)
                correction = CriterionCorrection("salt", "Recheck evidence.", observation=observation)
                with self.assertRaisesRegex(ValueError, message):
                    replace(self.answer, proposal=proposal)
                with self.assertRaisesRegex(ValueError, message):
                    self.answer.with_review(InstructorReview("Evidence review.", (correction,)))

    def test_rejects_duplicate_and_unknown_corrections(self):
        correction = CriterionCorrection("water", "Partial credit.", points=1)
        with self.assertRaisesRegex(ValueError, "Duplicate correction criterion"):
            self.answer.with_review(InstructorReview("Rescore.", (correction, correction)))
        unknown = replace(correction, criterion_id="unknown")
        with self.assertRaisesRegex(ValueError, "Unknown correction criterion"):
            self.answer.with_review(InstructorReview("Rescore.", (unknown,)))

    def test_rejects_missing_reasons(self):
        proposal = (replace(self.water, reason=" "), self.salt, self.surface_area)
        with self.assertRaisesRegex(ValueError, "a reason is required"):
            replace(self.answer, proposal=proposal)
        with self.assertRaisesRegex(ValueError, "needs a reason"):
            InstructorReview(" ")
        blank = CriterionCorrection("water", " ", points=1)
        with self.assertRaisesRegex(ValueError, "a reason is required"):
            self.answer.with_review(InstructorReview("Rubric review.", (blank,)))

    def test_points_only_correction_keeps_observation(self):
        correction = CriterionCorrection("water", "Partial credit.", points=1.5)
        reviewed = self.answer.with_review(InstructorReview("Rubric review.", (correction,)))
        self.assertEqual(reviewed.effective_scores[0].observation, self.water.observation)
        self.assertEqual(reviewed.effective_total, 1.5)

    def test_observation_only_correction_keeps_points(self):
        revised = Observation(ObservationKind.INSUFFICIENT, self.water.observation.passage)
        correction = CriterionCorrection("water", "The surface is not mentioned.", observation=revised)
        reviewed = self.answer.with_review(InstructorReview("Evidence review.", (correction,)))
        self.assertEqual(reviewed.effective_scores[0].observation, revised)
        self.assertEqual(reviewed.effective_total, self.answer.proposed_total)
