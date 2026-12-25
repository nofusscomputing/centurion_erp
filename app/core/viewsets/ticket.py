import importlib

from django.apps import apps

from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiResponse,
    PolymorphicProxySerializer
)

from rest_framework.reverse import reverse

from centurion_erp.access.permissions.super_user import SuperUserPermissions

from centurion_erp.api.viewsets.common.tenancy import SubModelViewSet

from centurion_erp.core.permissions.ticket import TicketPermission
from centurion_erp.core.models.ticket_base import TicketBase



def spectacular_request_serializers( serializer_type = 'Model'):

    serializers: dict = {}


    for model in apps.get_models():

        if issubclass(model, TicketBase):

            serializer_name = 'ticketbase'

            if model._meta.model_name != 'ticketbase':
                
                serializer_name += '_' + model._meta.model_name

            serializer_module = importlib.import_module(
                'centurion_erp.' + model._meta.app_label + '.serializers.' + str(
                    serializer_name
                )
            )

            serializers.update({
                str(model._meta.verbose_name).lower().replace(' ', '_'): getattr(serializer_module, serializer_type + 'Serializer')
            })

    return serializers



@extend_schema_view(
    create=extend_schema(
        summary = 'Create a Ticket',
        description='.',
        parameters = [
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the Ticket type. This is the name of the Ticket sub-model.',
                location = OpenApiParameter.PATH,
                type = str,
                required = False,
                allow_blank = True,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Tickets',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='Already exists',
                response = PolymorphicProxySerializer(
                    component_name = 'Tickets (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            201: OpenApiResponse(
                description = 'Created',
                response = PolymorphicProxySerializer(
                    component_name = 'Tickets (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing add permissions'),
        }
    ),
    destroy = extend_schema(
        summary = 'Delete a Ticket',
        description = '.',
        parameters =[
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the ticket type. This is the name of the Ticket sub-model.',
                location = OpenApiParameter.PATH,
                type = str,
                required = False,
                allow_blank = True,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Tickets',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            204: OpenApiResponse(description='Object deleted'),
            403: OpenApiResponse(description='User is missing delete permissions'),
        }
    ),
    list = extend_schema(
        summary = 'Fetch all Tickets',
        description='.',
        parameters = [
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the ticket type. This is the name of the Ticket sub-model.',
                location = OpenApiParameter.PATH,
                type = str,
                required = False,
                allow_blank = True,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Tickets',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'Tickets (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    retrieve = extend_schema(
        summary = 'Fetch a single ticket',
        description='.',
        parameters = [
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the ticket type. This is the name of the Ticket sub-model.',
                location = OpenApiParameter.PATH,
                type = str,
                required = False,
                allow_blank = True,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Tickets',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'Tickets (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    update = extend_schema(exclude = True),
    partial_update = extend_schema(
        summary = 'Update a Ticket',
        description = '.',
        parameters = [
            OpenApiParameter(
                name = 'tickets_type',
                description = 'Enter the ticket type. This is the name of the Ticket sub-model.',
                location = OpenApiParameter.PATH,
                type = str,
                required = False,
                allow_blank = True,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Tickets',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'Tickets (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing change permissions'),
        }
    ),
)
class ViewSet( SubModelViewSet ):

    _has_import: bool = False
    """User Permission"""

    _has_purge: bool = False
    """User Permission"""

    _has_triage: bool = False
    """User Permission"""

    base_model = TicketBase

    filterset_fields = [
        'is_deleted',
        'milestone',
        'organization',
        'project',
    ]

    model_kwarg = 'model_name'

    permission_classes = [
        TicketPermission | SuperUserPermissions,
    ]

    search_fields = [
        'title',
        'description'
    ]

    view_description = 'All Tickets'



    def get_back_url(self) -> str:

        if(
            self.back_url is None
            and self.kwargs.get(self.model_kwarg, None) is not None
            and self.kwargs.get('project_id', None) is None
        ):

            self.back_url = reverse(
                viewname = 'v2:_api_ticketbase_sub-list',
                request = None,
                kwargs = {
                    'app_label': self.model._meta.app_label,
                    'model_name': self.kwargs[self.model_kwarg],
                }
            )

        if(
            self.back_url is None
            and self.kwargs.get(self.model_kwarg, None) is not None
            and self.kwargs.get('project_id', None) is not None
        ):

            self.back_url = reverse(
                viewname = 'v2:_api_project-detail',
                request = None,
                kwargs = {
                    'pk': self.kwargs['project_id'],
                }
            )

        return self.back_url



    def get_meta_urls(self) -> dict[ str ] | dict[ str, dict[str] ]:

        _meta_urls = super().get_meta_urls()

        if 'sub_models' in _meta_urls:

            if 'project_id' not in self.kwargs:
                del _meta_urls['sub_models']['projecttaskticket']

            if 'project_id' in self.kwargs:
                _meta_urls['new'] = _meta_urls['sub_models']['projecttaskticket']['url']

        return self._meta_urls



    def get_queryset(self):

        if self._queryset is None:

            if(
                'project_id' in self.kwargs
            ):

                self._queryset = super().get_queryset().filter(
                    project_id = int( self.kwargs['project_id'] )
                )

            else:

                self._queryset = super().get_queryset()


        return self._queryset




@extend_schema_view( # prevent duplicate documentation of both /core/ticket endpoints
    create = extend_schema(exclude = True),
    destroy = extend_schema(exclude = True),
    list = extend_schema(exclude = True),
    retrieve = extend_schema(exclude = True),
    update = extend_schema(exclude = True),
    partial_update = extend_schema(exclude = True),
)
class NoDocsViewSet( ViewSet ):
    pass
