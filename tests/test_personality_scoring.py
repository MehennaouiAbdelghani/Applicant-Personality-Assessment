# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase

class TestPersonalityScoring(TransactionCase):

    def setUp(self):
        super(TestPersonalityScoring, self).setUp()
        
        # Create an applicant
        self.applicant = self.env['hr.applicant'].create({
            'name': 'Test Applicant',
            'partner_name': 'John Doe',
        })
        
        # Create questions
        self.q_extra = self.env['personality.test.question'].create({
            'name': 'I start conversations.',
            'dimension': 'extraversion',
            'reverse_scored': False,
        })
        self.q_extra_rev = self.env['personality.test.question'].create({
            'name': 'I keep in the background.',
            'dimension': 'extraversion',
            'reverse_scored': True,
        })

    def test_scoring_logic(self):
        # Create a result
        result = self.env['personality.test.result'].create({
            'applicant_id': self.applicant.id,
        })
        
        # Add answers
        # Q1: Score 5 (normal) -> 5
        # Q2: Score 1 (reverse) -> 5
        # Average extraversion score = (5 + 5) / 2 = 5
        # Scaled score = ((5-1)/4)*100 = 100%
        
        self.env['personality.test.answer'].create({
            'result_id': result.id,
            'question_id': self.q_extra.id,
            'score': 5,
        })
        self.env['personality.test.answer'].create({
            'result_id': result.id,
            'question_id': self.q_extra_rev.id,
            'score': 1,
        })
        
        result._compute_scores()
        
        self.assertEqual(result.extraversion_score, 100.0, "Extraversion score should be 100.0")
        self.assertEqual(result.overall_score, 100.0, "Overall score should be 100.0")

        # Change answer to Q2 to 5 (reverse) -> 1
        # Average extraversion score = (5 + 1) / 2 = 3
        # Scaled score = ((3-1)/4)*100 = 50%
        answer2 = result.answer_ids.filtered(lambda a: a.question_id == self.q_extra_rev)
        answer2.write({'score': 5})
        
        result._compute_scores()
        self.assertEqual(result.extraversion_score, 50.0, "Extraversion score should be 50.0")
