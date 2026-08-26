from odoo import fields, models
from odoo.exceptions import UserError
import xlsxwriter
import base64
from io import BytesIO


# =========================
# Student ID Model
# =========================
class ExcelStudentID(models.Model):
    _name = 'excel.student.id'
    _description = 'Excel Student ID'

    name = fields.Char(
        string='Student ID',
        required=True
    )


# =========================
# Student Model
# =========================
class ExcelStudent(models.Model):
    _name = 'excel.student'
    _description = 'Excel Student'

    student_id = fields.Many2one(
        'excel.student.id',
        string='Student ID'
    )

    name = fields.Char(
        string='Student Name',
        required=True
    )

    class_name = fields.Char(
        string='Class Name'
    )

    phone = fields.Char(
        string='Phone'
    )

    email = fields.Char(
        string='Email'
    )


# =========================
# Excel Report Wizard
# =========================
class StudentReportWizard(models.TransientModel):
    _name = 'student.excel.report.wizard'
    _description = 'Student Excel Report Wizard'

    excel_file = fields.Binary(
        string='Excel File',
        readonly=True
    )

    file_name = fields.Char(
        string='File Name',
        readonly=True
    )

    def action_generate_excel(self):
        self.ensure_one()

        students = self.env['excel.student'].search([])

        if not students:
            raise UserError('No student records found!')

        output = BytesIO()

        workbook = xlsxwriter.Workbook(output)
        sheet = workbook.add_worksheet('Student List')

        # =========================
        # Styles
        # =========================
        title_style = workbook.add_format({
            'bold': True,
            'align': 'center',
            'font_size': 14
        })

        subtitle_style = workbook.add_format({
            'bold': True,
            'align': 'center'
        })

        header_style = workbook.add_format({
            'bold': True,
            'border': 1,
            'align': 'center',
            'bg_color': '#D3D3D3'
        })

        cell_style = workbook.add_format({
            'border': 1
        })

        # =========================
        # Title
        # =========================
        sheet.merge_range(
            'A1:F1',
            'ABC INTERNATIONAL SCHOOL',
            title_style
        )

        sheet.merge_range(
            'A2:F2',
            'Student List Report',
            subtitle_style
        )

        # =========================
        # Headers
        # =========================
        headers = [
            'No.',
            'Student ID',
            'Student Name',
            'Class Name',
            'Phone',
            'Email'
        ]

        for col, header in enumerate(headers):
            sheet.write(3, col, header, header_style)

        # =========================
        # Student Data
        # =========================
        row = 4

        for number, student in enumerate(students, start=1):

            sheet.write(
                row,
                0,
                number,
                cell_style
            )

            sheet.write(
                row,
                1,
                student.student_id.name
                if student.student_id else '',
                cell_style
            )

            sheet.write(
                row,
                2,
                student.name or '',
                cell_style
            )

            sheet.write(
                row,
                3,
                student.class_name or '',
                cell_style
            )

            sheet.write(
                row,
                4,
                student.phone or '',
                cell_style
            )

            sheet.write(
                row,
                5,
                student.email or '',
                cell_style
            )

            row += 1
# =========================
        # Total
        # =========================
        sheet.write(
            row,
            0,
            f'Total Students : {len(students)}',
            subtitle_style
        )

        # =========================
        # Column Width
        # =========================
        sheet.set_column('A:A', 8)
        sheet.set_column('B:B', 15)
        sheet.set_column('C:C', 25)
        sheet.set_column('D:D', 15)
        sheet.set_column('E:E', 18)
        sheet.set_column('F:F', 30)

        # =========================
        # Close Workbook
        # =========================
        workbook.close()

        output.seek(0)

        self.excel_file = base64.b64encode(
            output.read()
        )

        self.file_name = 'Student_List_Report.xlsx'

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'student.excel.report.wizard',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
        }