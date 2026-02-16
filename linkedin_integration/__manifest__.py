{
    'name': 'Linkedin Integration',
    'summary': 'Integration with Linkedin and user can post from Odoo to Linkedin',
    'description': """
        Integration with Linkedin and user can post from Odoo to Linkedin
    """,
    'author': 'Hamna Sakhawat',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/linkedin_config_view.xml',
        'views/linkedin_post_view.xml',
        'views/linkedin_templates.xml'
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
