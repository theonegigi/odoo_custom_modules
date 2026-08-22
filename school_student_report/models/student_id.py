from odoo import models, fields

class StudentID(models.Model):
    _name = 'student.id'
    _description = 'Student Unique ID'

    name = fields.Char(string='Student ID', required=True)

    def name_get(self):
        res = []
        for rec in self:
            res.append((rec.id, rec.name))
        return res


class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'School Student Master'

    student_id = fields.Many2one('student.id', string='Student ID', required=True)
    name = fields.Char(string='Student Name', required=True)
    class_id = fields.Char(string='Class Name')
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')