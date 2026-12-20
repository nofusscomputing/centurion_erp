from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiResponse

from rest_framework.reverse import reverse

from centurion_erp.core.serializers.celery_log import (    # pylint: disable=W0611:unused-import
    TaskResult,
    TaskResultModelSerializer,
    TaskResultViewSerializer
)

from centurion_erp.api.viewsets.common.authenticated import AuthUserReadOnlyModelViewSet




@extend_schema_view(
    list = extend_schema(
        summary = 'Fetch all Celery Logs',
        description='',
        responses = {
            200: OpenApiResponse(description='', response=TaskResultViewSerializer),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    retrieve = extend_schema(
        summary = 'Fetch a single Celery Log',
        description='',
        responses = {
            200: OpenApiResponse(description='', response=TaskResultViewSerializer),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
)
class ViewSet(AuthUserReadOnlyModelViewSet):

    filterset_fields = [
        'periodic_task_name',
        'result',
        'status',
        'task_name',
        'worker',
    ]

    search_fields = [
        'result',
        'task_args',
        'task_name',
        'worker',
    ]

    model = TaskResult

    layout: dict = {
        'dataset': {
            "columns": [
                [
                    'task_id',
                    # {
                    #     "field": 'task_name',
                    #     "type": "link",
                    #     "key": "_self"
                    # },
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

    view_description = 'Task Logs'

    view_name = 'Celery Task Results'



    def get_meta_urls(self) -> dict[str] | dict[str, dict[str]]:

        if self._meta_urls is None:

            urls = super().get_meta_urls()

            suffix = 'list'

            if 'pk' in self.kwargs:
                suffix = 'detail'


            urls['self'] = reverse(
                viewname = f'v2:{self.basename}-{suffix}',
                request = None,
                kwargs = self.kwargs
            )


        return urls



    def get_serializer_class(self):

        if (
            self.action == 'list'
            or self.action == 'retrieve'
        ):

            self.serializer_class = globals()['TaskResultViewSerializer']

        else:

            self.serializer_class = globals()['TaskResultModelSerializer']

        return self.serializer_class
