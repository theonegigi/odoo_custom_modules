{
    'name': 'Student ID Card',
    'version': '18.0.1.0.0',
    'category':'School',
    'summary': 'Student ID Card PDF Report',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_id_card_views.xml',
        'views/student_id_card_menus.xml',
        'report/student_id_card_report.xml',
    ],
    'installable': True,
    'application': True,
    'license':'LGPL-3'
}