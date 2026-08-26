from odoo import models, fields, api

class Student(models.Model):
    _name = 'student.student'
    _description = 'Student'

    name = fields.Char(
        string='Student Name',
        required=True
    )

    student_code = fields.Char(
        string='Student Code',
        readonly=True,
        copy=False
    )

    def action_generate_student_code(self):
        for record in self:
            if not record.student_code:

                last_student = self.search(
                    [('student_code', '!=', False)],
                    order='id desc',
                    limit=1
                )

                number = 1

                if last_student and last_student.student_code:
                    try:
                        number = int(
                            last_student.student_code.replace('STD', '')
                        ) + 1
                    except ValueError:
                        number = 1

                record.student_code = 'STD%04d' % number