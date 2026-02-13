{
    'name': "Employee Job Description Tab",
    'version': '18.0.1.0.0',
    'depends': ['hr'],  # depends on the Employees / HR module
    'author': "Your Name",
    'category': 'Human Resources',
    'description': """
        Adds a Job Description tab with a rich text field to employee form.
    """,
    'data': [
        'views/employee_views.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
}