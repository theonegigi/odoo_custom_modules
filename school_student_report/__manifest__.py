{
    'name': 'School Student Report',
    'version': '18.0.1.0.0',
    'author': 'Your Name',
    'summary': 'Student List Excel Report with Many2one ID',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/school_student_id_views.xml',
        'views/school_student_id_menus.xml'
    ],
    'installable': True,
    'application': True,
}