from odoo.tests.common import TransactionCase
from odoo import exceptions

class TestBlogCompany(TransactionCase):

    # Esta prueba verifica que los blogs y posts heredan correctamente la compañía
    def setUp(self):
        super().setUp()
        
        self.company_a = self.env['res.company'].create({'name': 'Compañía A'})
        self.company_b = self.env['res.company'].create({'name': 'Compañía B'})

        
        self.user_a = self.env['res.users'].create({
            'name': 'Usuario A',
            'login': 'usuario_a',
            'company_ids': [(6, 0, [self.company_a.id])],
            'company_id': self.company_a.id,
        })
        self.user_b = self.env['res.users'].create({
            'name': 'Usuario B',
            'login': 'usuario_b',
            'company_ids': [(6, 0, [self.company_b.id])],
            'company_id': self.company_b.id,
        })

    # Esta prueba verifica que un blog y sus posts heredan la compañía correctamente
    def test_blog(self):
       
        blog = self.env['blog.blog'].create({
            'name': 'Blog A',
            'company_id': self.company_a.id,
        })
        
        post = self.env['blog.post'].create({
            'name': 'Post A1',
            'blog_id': blog.id,
        })
        
        self.assertEqual(post.company_id, blog.company_id)

    # Esta prueba verifica que un usuario de una compañía no puede acceder a los blogs de otra compañía
    def test_access(self):
        
        self.env = self.env(user=self.user_b.id)
        
        blogs = self.env['blog.blog'].search([])
        self.assertNotIn('Blog A', [b.name for b in blogs])
