from odoo import models, fields, api

class Blog(models.Model):
    _inherit = 'blog.blog'

    # Añadimos el campo de company_id para gestionar multi-compañía haciendolo obligatorio
    company_id = fields.Many2one(
        'res.company', 
        string='Compañía', 
        required=True,
        default=lambda self: self.env.company
    )


    # Sobreescribimos el método de crear para que siempre asigne la compañía actual si no se proporciona
    @api.model
    def create(self, vals):
        if 'company_id' not in vals:
            vals['company_id'] = self.env.company.id
        return super().create(vals)
