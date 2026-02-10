# -*- coding: utf-8 -*-
from odoo import models, fields, api

class PersonalityTestQuestion(models.Model):
    _name = 'personality.test.question'
    _description = 'Personality Test Question'
    _order = 'sequence, id'

    name = fields.Text(string='Question', required=True, translate=True)
    dimension = fields.Selection([
        ('openness', 'Openness'),
        ('conscientiousness', 'Conscientiousness'),
        ('extraversion', 'Extraversion'),
        ('agreeableness', 'Agreeableness'),
        ('neuroticism', 'Neuroticism'),
    ], string='Dimension', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    reverse_scored = fields.Boolean(string='Reverse Scored', 
                                    help="If checked, 1 becomes 5, 2 becomes 4, etc.")
    active = fields.Boolean(string='Active', default=True)
