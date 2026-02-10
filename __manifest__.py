# -*- coding: utf-8 -*-
{
    'name': 'Applicant Personality Assessment',
    'version': '17.0.1.0.0',
    'category': 'Human Resources/Recruitment',
    'summary': 'Big Five Personality Assessment for job applicants integrated with recruitment process.',
    'description': """
Applicant Personality Assessment (Big Five)
=========================================
This module allows job applicants to take a personality test based on the Big Five personality model.
The results are integrated directly into the hr_recruitment module for HR assessment.

Key Features:
-------------
* Configurable Big Five questions.
* Scoring logic (0-100) for Openness, Conscientiousness, Extraversion, Agreeableness, and Neuroticism.
* Public website portal for applicants to take the test securely via token.
* Integration with HR Recruitment (hr.applicant).
* Analytics and assessment reports.
    """,
    'author': 'abdelghani mehennaoui',
    'website': 'https://www.yourwebsite.com',
    'license': 'LGPL-3',
    'depends': [
        'website',
        'hr_recruitment',
        'mail',
        'hr',
    ],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/personality_test_data.xml',
        'data/mail_template_data.xml',
        'views/personality_test_question_views.xml',
        'views/personality_test_result_views.xml',
        'views/hr_applicant_views.xml',
        'views/personality_test_templates.xml',
        'views/personality_test_menus.xml',
        'report/personality_test_report_templates.xml',
        'report/personality_test_reports.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'website_personality_test/static/src/css/personality_test.css',
            'website_personality_test/static/src/js/personality_test.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
