{
    'name': 'Production Task Tracker',
    'version': '1.0',
    'summary': 'Minimalist task tracker for manufacturing',
    'description': """
        Simple task tracking for caps/polysheet manufacturing
        with department-based tasks and quick status updates
    """,
    'author': 'Your Company',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/production_task_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'images': ['static/description/icon.png'],
}