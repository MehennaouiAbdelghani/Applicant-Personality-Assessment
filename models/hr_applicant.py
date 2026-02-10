# -*- coding: utf-8 -*-
from odoo import models, fields, api, _

class HrApplicant(models.Model):
    _inherit = 'hr.applicant'

    personality_test_ids = fields.One2many('personality.test.result', 'applicant_id', string='Personality Tests')
    personality_test_count = fields.Integer(string='Test Count', compute='_compute_test_count')
    
    # We might want to show the latest result score directly on applicant
    latest_personality_score = fields.Float(string='Personality Score', compute='_compute_latest_score')

    @api.depends('personality_test_ids')
    def _compute_test_count(self):
        for applicant in self:
            applicant.personality_test_count = len(applicant.personality_test_ids)

    @api.depends('personality_test_ids.overall_score', 'personality_test_ids.state')
    def _compute_latest_score(self):
        for applicant in self:
            latest = applicant.personality_test_ids.filtered(lambda r: r.state in ('submitted', 'reviewed', 'validated'))
            if latest:
                applicant.latest_personality_score = latest[0].overall_score
            else:
                applicant.latest_personality_score = 0.0

    def action_send_personality_test(self):
        self.ensure_one()
        # Create a new test result if one doesn't exist in draft
        draft_test = self.personality_test_ids.filtered(lambda r: r.state == 'draft')
        if not draft_test:
            draft_test = self.env['personality.test.result'].create({
                'applicant_id': self.id,
            })
        else:
            draft_test = draft_test[0]

        template = self.env.ref('website_personality_test.mail_template_personality_test_invitation', raise_if_not_found=False)
        if template:
            template.send_mail(self.id, force_send=True)
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Success'),
                'message': _('Personality test invitation sent to %s') % self.partner_name,
                'sticky': False,
            }
        }

    def action_view_personality_tests(self):
        self.ensure_one()
        return {
            'name': _('Personality Tests'),
            'type': 'ir.actions.act_window',
            'res_model': 'personality.test.result',
            'view_mode': 'tree,form',
            'domain': [('applicant_id', '=', self.id)],
            'context': {'default_applicant_id': self.id},
        }
