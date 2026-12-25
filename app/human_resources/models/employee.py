from django.conf import settings
from django.db import models

from centurion_erp.access.models.contact import Contact



class Employee(
    Contact
):

    documentation = ''

    _is_submodel = True


    class Meta:

        ordering = [
            'email',
        ]

        verbose_name = 'Employee'

        verbose_name_plural = 'Employees'


    employee_number = models.BigIntegerField(
        blank = False,
        help_text = 'Employees identification number.',
        null = False,
        unique = True,
        verbose_name = 'Employee Number'
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        blank = True,
        help_text = 'Employee User Account',
        null = True,
        on_delete = models.PROTECT,
        related_name = 'employee',
        verbose_name = 'User',
    )


    def __str__(self) -> str:

        return self.f_name + ' ' + self.l_name

    page_layout: dict = {
        "dataset": {
            "columns": [
                [
                    {
                        "field": "employee_number",
                        "type": "link",
                        "key": "_self"
                    },
                    'f_name',
                    'l_name',
                    'email',
                    'organization',
                    'created',
                ]
            ]
        },
        "detail": [
            {
                "name": "Details",
                "slug": "details",
                "sections": [
                    {
                        "layout": "double",
                        "left": [
                            'organization',
                            'created',
                            'modified',
                        ],
                        "right": [
                            'model_notes',
                            'directory',
                        ]
                    },
                    {
                        "name": "Personal Details",
                        "layout": "double",
                        "left": [
                            'display_name',
                            'dob',
                        ],
                        "right": [
                            'f_name',
                            'm_name',
                            'l_name',
                        ]
                    },
                    {
                        "name": "Contact Details",
                        "layout": "double",
                        "left": [
                            'email',
                        ],
                        "right": [
                            '',
                        ]
                    },
                    {
                        "name": "Employee Details",
                        "layout": "double",
                        "left": [
                            'employee_number',
                        ],
                        "right": [
                            'user',
                        ]
                    }
                ]
            },
            {
                "name": "Knowledge Base",
                "slug": "kb_articles",
                "sections": [
                    {
                        "layout": "table",
                        "field": "knowledge_base",
                    }
                ]
            },
            {
                "name": "Notes",
                "slug": "notes",
                "sections": []
            },
        ],
        "table": [
            {
                "field": "employee_number",
                "type": "link",
                "key": "_self"
            },
            'f_name',
            'l_name',
            'email',
            'organization',
            'created',
        ]
    }
