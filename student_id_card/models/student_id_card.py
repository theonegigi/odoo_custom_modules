from odoo import models, fields, api

class StudentIDCard(models.Model):
    _name = 'student.id.card'
    _description = 'Student ID Card'

    name = fields.Char(
        string='Student Name',
        required=True
    )

    student_code = fields.Char(
        string='Student ID',
        required=True
    )

    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string='Gender'
    )

    date_of_birth = fields.Date(
        string='Date of Birth'
    )

    class_name = fields.Char(
        string='Class'
    )

    academic_year = fields.Char(
        string='Academic Year'
    )

    date_of_issue = fields.Date(
        string='Date of Issue'
    )

    subject_ids = fields.One2many(
        'student.id.subject',
        'student_card_id',
        string='Subjects'
    )


class StudentIDSubject(models.Model):
    _name = 'student.id.subject'
    _description = 'Student ID Card Subject'

    student_card_id = fields.Many2one(
        'student.id.card',
        string='Student'
    )

    subject_code = fields.Char(
        string='Subject Code',
        required=True
    )

    subject_name = fields.Char(
        string='Subject Name',
        required=True
    )

    teacher = fields.Char(
        string='Teacher'
    )