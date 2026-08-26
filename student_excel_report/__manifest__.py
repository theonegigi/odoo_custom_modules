{
    'name': 'Student Excel Report',
    'version': '18.0.1.0.0',
    'category':'School',
    'author': 'Your Name',
    'summary': 'Student List Excel Report',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_report_views.xml',
        'views/student_report_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license':'LGPL-3'
}