# -*- coding: utf-8 -*-
from odoo import http, _
from odoo.http import request

class PersonalityTestController(http.Controller):

    @http.route(['/personality-test/<string:token>'], type='http', auth="public", website=True)
    def personality_test_form(self, token, **kwargs):
        test_result = request.env['personality.test.result'].sudo().search([('token', '=', token)], limit=1)
        if not test_result:
            return request.render('website.404')
        
        if test_result.state != 'draft':
            return request.render('website_personality_test.personality_test_already_submitted', {
                'applicant_name': test_result.applicant_id.partner_name or test_result.applicant_id.name
            })

        questions = request.env['personality.test.question'].sudo().search([('active', '=', True)], order='sequence')
        
        return request.render('website_personality_test.personality_test_page', {
            'test_result': test_result,
            'questions': questions,
            'applicant': test_result.applicant_id,
        })

    @http.route(['/personality-test/submit'], type='http', auth="public", methods=['POST'], website=True, csrf=True)
    def personality_test_submit(self, **post):
        token = post.get('token')
        test_result = request.env['personality.test.result'].sudo().search([('token', '=', token)], limit=1)
        
        if not test_result or test_result.state != 'draft':
            return request.redirect('/')

        # Extract answers
        for key, value in post.items():
            if key.startswith('question_'):
                question_id = int(key.split('_')[1])
                score = int(value)
                request.env['personality.test.answer'].sudo().create({
                    'result_id': test_result.id,
                    'question_id': question_id,
                    'score': score,
                })

        test_result.sudo().action_submit()
        
        return request.render('website_personality_test.personality_test_success', {
            'applicant_name': test_result.applicant_id.partner_name or test_result.applicant_id.name
        })
