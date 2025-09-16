from odoo import models, fields, api

class BlogPost(models.Model):
    _inherit = 'blog.post'

    # Añadimos el campo de company_id relacionado con el blog para gestionar multi-compañía
    company_id = fields.Many2one(
        'res.company',
        string='Compañía',
        related='blog_id.company_id',
        store=True,
        readonly=True,
        index=True
    )
