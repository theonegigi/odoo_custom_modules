from odoo import models, fields
from odoo.exceptions import UserError
import xlsxwriter
from io import BytesIO
import base64

class StudentReportWizard(models.TransientModel):
    _name = 'student.report.wizard'
    _description = 'Student List Excel Report Wizard'

    excel_file = fields.Binary(string='Download Excel File', readonly=True)
    file_name = fields.Char(string='File Name', readonly=True)

    def action_create_excel(self):
        self.ensure_one()
        students = self.env['school.student'].search([])

        if not students:
            raise UserError("No student records found!")

        output = BytesIO()
        workbook = xlsxwriter.Workbook(output)
        sheet = workbook.add_worksheet('Student List')

        bold_center = workbook.add_format({'bold': True, 'align': 'center'})
        header_style = workbook.add_format({'bold': True, 'bg_color': '#D3D3D3', 'border': 1})
        cell_style = workbook.add_format({'border': 1})

        sheet.merge_range('A1:F1', 'ABC INTERNATIONAL SCHOOL', bold_center)
        sheet.merge_range('A2:F2', 'Student List Report', bold_center)

        headers = ['No.', 'Student ID', 'Student Name', 'Class Name', 'Phone', 'Email']
        for col_num, head in enumerate(headers):
            sheet.write(3, col_num, head, header_style)

        row = 4
        total = 0
        for stu in students:
            total += 1
            sheet.write(row, 0, total, cell_style)
            sheet.write(row, 1, stu.student_id.name or '', cell_style)
            sheet.write(row, 2, stu.name or '', cell_style)
            sheet.write(row, 3, stu.class_id or '', cell_style)
            sheet.write(row, 4, stu.phone or '', cell_style)
            sheet.write(row, 5, stu.email or '', cell_style)
            row += 1

        sheet.write(row, 0, f'Total Students : {total}', bold_center)

        workbook.close()
        output.seek(0)

        self.excel_file = base64.b64encode(output.read())
        self.file_name = 'Student_List_Report.xlsx'

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'student.report.wizard',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }