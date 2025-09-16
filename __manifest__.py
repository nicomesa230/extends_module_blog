{
    'name': 'Extends module blog',
    'version': '1.0',
    'summary': 'Extensión del modulo blog',
    'category': 'Localization/Spain',
    'description': """
        Este módulo agrega multicompañía y separa blogs por compañia, para que se puedan publicar blogs diferentes de cada compañía.
        """,
    'author': 'Nico Mesa',
    'website': 'https://github.com/nicomesa230/extends_module_blog',
    'depends': ['website_blog'],
    'data': [
        'security/ir.model.access.csv',
        'security/blog_rules.xml',
        'views/post_form_view.xml',
        'views/blog_form_view.xml',
    ],
    'images': ['static/description/icon.png'],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}