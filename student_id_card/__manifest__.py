{
    'name': 'School Student ID Card',
    'version': '18.0.1.0.0',
    'author': 'ZbyE Solution',
    'summary': 'Generate Simple Student ID Card PDF',
    'description': 'Clean Student ID Card Report without colors & signatures',
    'depends': ['base','web'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_master_views.xml',
        'views/student_subject_views.xml',
        'views/student_id_card_menus.xml',
        'reports/student_id_card_report.xml'
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
}