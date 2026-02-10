# -*- coding: utf-8 -*-
import uuid
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class PersonalityTestResult(models.Model):
    _name = 'personality.test.result'
    _description = 'Personality Test Result'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'test_date desc'

    applicant_id = fields.Many2one('hr.applicant', string='Applicant', required=True, ondelete='cascade', index=True)
    job_id = fields.Many2one('hr.job', related='applicant_id.job_id', store=True, string="Job Position")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('reviewed', 'Reviewed'),
        ('validated', 'Validated'),
    ], string='Status', default='draft', tracking=True)
    
    test_date = fields.Datetime(string='Test Date', default=fields.Datetime.now)
    token = fields.Char(string='Token', default=lambda self: str(uuid.uuid4()), copy=False)
    
    answer_ids = fields.One2many('personality.test.answer', 'result_id', string='Answers')
    
    # Score fields
    openness_score = fields.Float(string='Openness', compute='_compute_scores', store=True)
    conscientiousness_score = fields.Float(string='Conscientiousness', compute='_compute_scores', store=True)
    extraversion_score = fields.Float(string='Extraversion', compute='_compute_scores', store=True)
    agreeableness_score = fields.Float(string='Agreeableness', compute='_compute_scores', store=True)
    neuroticism_score = fields.Float(string='Neuroticism', compute='_compute_scores', store=True)
    overall_score = fields.Float(string='Overall Score', compute='_compute_scores', store=True)
    
    reviewer_id = fields.Many2one('res.users', string='Reviewer', tracking=True)
    notes = fields.Text(string='Notes')

    @api.depends('answer_ids', 'answer_ids.score')
    def _compute_scores(self):
        for record in self:
            dims = {
                'openness': [],
                'conscientiousness': [],
                'extraversion': [],
                'agreeableness': [],
                'neuroticism': [],
            }
            
            for answer in record.answer_ids:
                score = answer.score
                if answer.question_id.reverse_scored:
                    score = 6 - score # 1->5, 2->4, 3->3, 4->2, 5->1
                
                dims[answer.question_id.dimension].append(score)
            
            total_avg = 0
            dim_count = 0
            
            for dim, scores in dims.items():
                if scores:
                    # Scale Conversion: ((average - 1) / 4) * 100
                    avg = sum(scores) / len(scores)
                    scaled_score = ((avg - 1) / 4.0) * 100.0
                    setattr(record, f'{dim}_score', scaled_score)
                    total_avg += scaled_score
                    dim_count += 1
                else:
                    setattr(record, f'{dim}_score', 0.0)
            
            record.overall_score = total_avg / dim_count if dim_count > 0 else 0.0

    def action_submit(self):
        self.ensure_one()
        if not self.answer_ids:
            raise ValidationError(_("Cannot submit a test with no answers."))
        self.write({'state': 'submitted', 'test_date': fields.Datetime.now()})

    def action_review(self):
        self.write({'state': 'reviewed', 'reviewer_id': self.env.user.id})

    def action_validate(self):
        self.write({'state': 'validated'})

    def action_reset(self):
        self.write({'state': 'draft'})

class PersonalityTestAnswer(models.Model):
    _name = 'personality.test.answer'
    _description = 'Personality Test Answer'

    result_id = fields.Many2one('personality.test.result', string='Result', ondelete='cascade', required=True)
    question_id = fields.Many2one('personality.test.question', string='Question', required=True)
    score = fields.Integer(string='Score', help="Rating from 1 to 5")
    
    _sql_constraints = [
        ('unique_question_per_result', 'unique(result_id, question_id)', 'An applicant can only answer a question once per test.')
    ]
