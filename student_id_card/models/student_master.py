from odoo import models, fields

class StudentMaster(models.Model):
    _name = 'school.student.master'
    _description = 'Student Master Information'

    name = fields.Char(string='Student Name', required=True)
    student_id = fields.Char(string='Student ID', required=True)
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender')
    date_of_birth = fields.Date(string='Date of Birth')
    class_name = fields.Char(string='Class')
    academic_year = fields.Char(string='Academic Year')
    date_issue = fields.Date(string='Date of Issue')
    subject_ids = fields.One2many(
        'school.student.subject', 'master_id',
        string='Subjects & Teachers'
    )