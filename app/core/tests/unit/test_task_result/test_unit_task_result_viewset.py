import pytest

from centurion_erp.api.tests.unit.viewset.test_unit_authenticated_viewset import (
    AuthUserReadOnlyModelViewSetInheritedCases
)

from centurion_erp.core.viewsets.celery_log import ViewSet

from django_celery_results.models import TaskResult



@pytest.mark.tickets
@pytest.mark.model_ticketbase
class ViewsetTestCases(
    AuthUserReadOnlyModelViewSetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet


    @property
    def parameterized_class_attributes(self):
        return {
            '_log': {
                'type': type(None),
            },
            '_model_documentation': {
                'type': type(None),
            },
            'back_url': {
                'type': type(None),
            },
            'documentation': {
                'type': type(None),
            },
            'filterset_fields': {
                'value': [
                    'periodic_task_name',
                    'result',
                    'status',
                    'task_name',
                    'worker',
                ]
            },
            'layout': {
                'value': {
                    'dataset': {
                        "columns": [
                            [
                                'task_id',
                                'id',
                                'task_name',
                                'status',
                                'date_done',
                                'date_created',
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
                                        'id',
                                        'task_id',
                                        'periodic_task_name',
                                        'task_name',
                                        'status',
                                    ],
                                    "right": [
                                        'worker',
                                        'task_kwargs',
                                        'date_created',
                                        'date_done',
                                        'result',
                                    ]
                                },
                                {
                                    "layout": "single",
                                    "fields": [
                                        "task_args"
                                    ]
                                }
                            ]
                        },
                    ],
                    'table': [
                        'id',
                        'task_id',
                        'task_name',
                        'status',
                        'date_done',
                        'date_created',
                    ]
                }
            },
            'model': {
                'value': TaskResult
            },
            'model_documentation': {
                'type': type(None),
            },
            'search_fields': {
                'value': [
                    'result',
                    'task_args',
                    'task_name',
                    'worker',
                ]
            },
            'serializer_class': {
                'type': type(None),
            },
            'view_description': {
                'value': 'Task Logs'
            },
            'view_name': {
                'value': 'Celery Task Results',
            },
            'view_serializer_name': {
                'type': type(None),
            },
        }



class TaskResultViewsetInheritedCases(
    ViewsetTestCases,
):
    pass


@pytest.mark.module_core
class TaskResultViewsetPyTest(
    ViewsetTestCases,
):

    pass
