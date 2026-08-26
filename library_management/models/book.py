from odoo import fields, models

class Book(models.Model):
    _name = "library.book"
    _description = "Library Book"
    _inherit = ["mail.thread"]

    name = fields.Char(string='Book Name', required=True, tracking=True)
    isbn = fields.Char(string='ISBN', required=True, index=True)
    author = fields.Char(string='Author', required=True)
    publisher = fields.Char(string='Publisher')
    publish_date = fields.Date(string='Publish Date')
    genre = fields.Selection([
        ('fiction', 'Fiction'),
        ('non_fiction', 'Non-Fiction'),
        ('science', 'Science'),
        ('history', 'History'),
        ('biography', 'Biography'),
        ('romance', 'Romance')
    ], string='Genre', default='fiction')
    price = fields.Float(string='Price', digits=(10, 2))
    total_copies = fields.Integer(string="Total Copies", default=1)
    available_copies = fields.Integer(string='Available Copies', default=1)
    is_available = fields.Boolean(string='Is Available', default=True)
    active = fields.Boolean(string='Active', default=True)

class BookExtension(models.Model):
    _inherit = "library.book"
    _description = "Library Book Extension Fields"

    category = fields.Selection([
        ('fiction', 'Fiction'),
        ('science', 'Science'),
        ('History', 'History')
    ], string="Category", default="fiction")
    shelf_number = fields.Char(string='Shelf Number')
    language = fields.Selection([
        ('en', 'English'),
        ('my', 'Myanmar'),
        ('other', 'Other')
    ], string='Language', default='en')

class EBook(models.Model):
    _name = "library.ebook"
    _inherit = "library.book"
    _description = "E-Book"

    file_format = fields.Selection([
        ('pdf', 'PDF'),
        ('epub', 'EPUB'),
        ('mobi', 'MOBI')
    ], string='File Format', required=True, default='pdf')
    file_size_mb = fields.Float(string="File Size (MB)", digits=(8, 2))
    download_link = fields.Char(string="Download Link")

class BookArchive(models.Model):
    _name = "library.book.archive"
    _description = "Archived Book Record"
    _inherits = {"library.book": "book_id"}

    book_id = fields.Many2one(
        "library.book",
        string="Original Book",
        required=True,
        ondelete="cascade"
    )

    archive_date = fields.Date(string='Archive Date', default=fields.Date.today)
    archive_reason = fields.Selection([
        ('old', 'Outdated/Old Version'),
        ('damaged', 'Damaged'),
        ('replaced', 'Replaced by New Edition'),
        ('other', 'Other')
    ], string='Reason', required=True, default='other')
    notes = fields.Text(string='Archive Notes')