from odoo import fields, models

class Employee(models.Model):
    _inherit = 'hr.employee'

    job_description = fields.Html(
        string="Job Description",
        help="Detailed job description, responsibilities, requirements, etc.",
    )