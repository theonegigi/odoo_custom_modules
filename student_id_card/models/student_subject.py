from odoo import models, fields

class StudentSubject(models.Model):
    _name = 'school.student.subject'
    _description = 'Student Subject List'

    master_id = fields.Many2one('school.student.master', string='Student')
    subject_code = fields.Char(string='Subject Code', required=True)
    name = fields.Char(string='Subject Name', required=True)
    teacher_name = fields.Char(string='Teacher Name')