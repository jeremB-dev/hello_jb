from odoo import models, fields

class LibraryBook(models.Model):
	_name = "library.book"
	_description = "Library Book"

	name = fields.Char("Title", required=True)
	author_id = fields.Many2one("library.author", string="Author")
	date_published = fields.Date("Published on")
	pages = fields.Integer("Number of Page")
	active = fields.Boolean("Active?", default=True)
