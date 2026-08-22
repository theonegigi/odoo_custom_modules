from odoo import api,fields,models

class SchoolStudent(models.Model):
    _name = "school.student"
    _description = "Student Information"

    name = fields.Char(string="Student Name", required=True)
    student_code = fields.Char(string="Student Code", readonly=True)



