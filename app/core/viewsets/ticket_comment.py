import importlib

from django.apps import apps
from django.db import models

from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiTypes, OpenApiResponse, PolymorphicProxySerializer

from centurion_erp.access.permissions.super_user import SuperUserPermissions

from centurion_erp.api.viewsets.common.tenancy import SubModelViewSet

from centurion_erp.core.permissions.ticket import TicketPermission
from centurion_erp.core.serializers.ticketcommentbase import ModelSerializer
from centurion_erp.core.models.ticket_comment_base import (
    TicketBase,
    TicketCommentBase
)



def spectacular_request_serializers( serializer_type = 'Model'):

    serializers: dict = {}


    for model in apps.get_models():

        if issubclass(model, TicketCommentBase):

            serializer_name = model._meta.model_name

            if model._meta.model_name != 'ticketcommentbase':

                base_model = model()._base_model._meta.model_name
                
                serializer_name = f"{base_model}_{model._meta.model_name}"


            serializer_module = importlib.import_module(
                'centurion_erp.' + model._meta.app_label + '.serializers.' + str(
                    serializer_name
                )
            )

            serializers.update({
                model._meta.model_name: getattr(serializer_module, serializer_type + 'Serializer')
            })

    return serializers



@extend_schema_view(
    create=extend_schema(
        summary = 'Create a ticket comment',
        description="""Ticket Comment API requests depend upon the users permission and comment type. 
        To view an examaple of a request, select the correct schema _Link above example, called schema_.

        Responses from the API are the same for all users when the request returns 
        status `HTTP/20x`.
        """,
        parameters = [
            OpenApiParameter(
                name = 'ticket_id',
                location = 'path',
                type = OpenApiTypes.INT64
            ),
            OpenApiParameter(
                allow_blank = False,
                default = 'comment',
                name = 'model_name',
                type = OpenApiTypes.STR,
                location = OpenApiParameter.PATH,
                required = True,
                description = 'Type of comment being made.',
                enum = list( spectacular_request_serializers().keys() ),
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Ticket Comment',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='Already exists',
                response = PolymorphicProxySerializer(
                    component_name = 'Ticket Comment (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            201: OpenApiResponse(
                description = 'Created',
                response = PolymorphicProxySerializer(
                    component_name = 'Ticket Comment (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing add permissions'),
        }
    ),
    destroy = extend_schema(
        summary = 'Delete a ticket comment',
        description = '',
        parameters = [
            OpenApiParameter(
                name = 'id',
                location = 'path',
                type = int
            ),
            OpenApiParameter(
                name = 'ticket_id',
                location = 'path',
                type = int
            ),
            OpenApiParameter(
                allow_blank = False,
                default = 'comment',
                name = 'model_name',
                type = OpenApiTypes.STR,
                location = OpenApiParameter.PATH,
                required = True,
                description = 'Type of comment being made.',
                enum = list( spectacular_request_serializers().keys() ),
            ),
        ],
        responses = {
            204: OpenApiResponse(description=''),
            403: OpenApiResponse(description='User is missing delete permissions'),
        }
    ),
    list = extend_schema(
        summary = 'Fetch all ticket comments',
        description='',
        parameters = [
            OpenApiParameter(
                name = 'ticket_id',
                location = 'path',
                type = int
            ),
            OpenApiParameter(
                allow_blank = False,
                default = 'comment',
                name = 'model_name',
                type = OpenApiTypes.STR,
                location = OpenApiParameter.PATH,
                required = True,
                description = 'Type of comment being made.',
                enum = list( spectacular_request_serializers().keys() ),
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Ticket Comment',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'Ticket Comment (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    retrieve = extend_schema(
        summary = 'Fetch a single ticket comment',
        description='',
        parameters = [
            OpenApiParameter(
                name = 'id',
                location = 'path',
                type = int
            ),
            OpenApiParameter(
                name = 'ticket_id',
                location = 'path',
                type = int
            ),
            OpenApiParameter(
                allow_blank = False,
                default = 'comment',
                name = 'model_name',
                type = OpenApiTypes.STR,
                location = OpenApiParameter.PATH,
                required = True,
                description = 'Type of comment being made.',
                enum = list( spectacular_request_serializers().keys() ),
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Ticket Comment',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'Ticket Comment (View)',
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
        summary = 'Update a ticket comment',
        description = '',
        parameters = [
            OpenApiParameter(
                name = 'id',
                location = 'path',
                type = int
            ),
            OpenApiParameter(
                name = 'ticket_id',
                location = 'path',
                type = int
            ),
            OpenApiParameter(
                allow_blank = False,
                default = 'comment',
                name = 'model_name',
                type = OpenApiTypes.STR,
                location = OpenApiParameter.PATH,
                required = True,
                description = 'Type of comment being made.',
                enum = list( spectacular_request_serializers().keys() ),
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'Ticket Comment',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'Ticket Comment (View)',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing change permissions'),
        }
    ),
)
class ViewSet(
    SubModelViewSet
):

    _has_import: bool = False
    """User Permission"""

    _has_purge: bool = False
    """User Permission"""

    _has_triage: bool = False
    """User Permission"""

    base_model = TicketCommentBase

    filterset_fields = [
        'category',
        'external_system',
        'external_system',
        'is_template',
        'organization',
        'parent',
        'source',
        'template',
    ]

    search_fields = [
        'body',
    ]

    model_kwarg = 'model_name'

    parent_model = TicketBase

    parent_model_pk_kwarg = 'ticket_id'

    permission_classes = [
        TicketPermission | SuperUserPermissions,
    ]


    @property
    def perms_map(self) -> dict[str, list[str]] | dict:
        """Additional Ticket Comment Permissions

        The following additional permissions are required:

        - Ticket Triage Permission required for interacting with `Task`
          comment, with the exception of viewing the task comment.

        Returns:
            dict[str, list[str]]: Additional required permissions
            dict: No Additional permissions required
        """

        if getattr(self, '_perms_map', None) is None:

            try:

                ticket = None
                ticket_pk = None

                if(
                    self.model_kwarg in self.kwargs
                    and self.parent_model_pk_kwarg in self.kwargs
                ):

                    ticket_pk = int( self.kwargs[self.parent_model_pk_kwarg] )

                elif 'pk' in self.kwargs:

                    ticket_pk = self.model.objects.get(
                        pk = int(self.kwargs['pk'])
                    ).ticket.id


                if ticket_pk:

                    ticket = self.parent_model.objects.get(
                        pk = ticket_pk
                    ).get_related_model()


                if(
                    self.model()._base_model._meta.model_name == 'ticketcommentaction'
                    or self.model._meta.model_name == 'ticketcommentaction'
                    ):

                    action_comment_import_permission: str = f'{self.model._meta.app_label}.import_{self.model._meta.model_name}'

                    self._perms_map: dict[str, list[str]] = {
                        'POST': [ action_comment_import_permission ],
                    }

                elif ticket:

                    ticket_triage_permission: str = f'{ticket._meta.app_label}.triage_{ticket._meta.model_name}'

                    if self.model._meta.model_name == 'ticketcommenttask':

                        self._perms_map: dict[str, list[str]] = {
                            'POST': [ ticket_triage_permission ],
                            'PUT': [ ticket_triage_permission ],
                            'PATCH': [ ticket_triage_permission ],
                            'DELETE': [ ticket_triage_permission ],
                        }

            except Exception:
                self.get_log().exception(
                    msg = 'Error occured whilst obtaining permission map.'
                )


        return getattr(self, '_perms_map', {})


    view_description = 'Comments made on Ticket'



    def get_meta_urls(self) -> dict[ str ] | dict[ str, dict[str] ]:

        meta_urls = super().get_meta_urls()

        if 'sub_models' in meta_urls:

            sub_models = {}
            for key, value in meta_urls['sub_models'].items():

                if str(key).startswith('ticketcommentaction'):
                    continue


                sub_models[key] = value


            meta_urls['sub_models'] = sub_models

        return meta_urls



    def get_queryset(self):

        if self._queryset is None:

            self._queryset = super().get_queryset()

            self._queryset = self._queryset.filter(
                models.Q(private = self._has_triage)
                |
                (
                    models.Q(user = self.request.user.get_entity())
                        &
                    models.Q(private = True)
                )
                |
                models.Q(private = False)

            )


            if 'parent_id' in self.kwargs:

                self._queryset = self._queryset.filter(parent=self.kwargs['parent_id'])

            else:

                self._queryset = self._queryset.filter(parent=None)


            if 'ticket_id' in self.kwargs:

                self._queryset = self._queryset.filter(ticket=self.kwargs['ticket_id'])

            if 'pk' in self.kwargs:

                self._queryset = self._queryset.filter(pk = self.kwargs['pk'])


        return self._queryset





@extend_schema_view( # prevent duplicate documentation of both /core/ticket_comment endpoints
    create = extend_schema(exclude = True),
    destroy = extend_schema(exclude = True),
    list = extend_schema(exclude = True),
    retrieve = extend_schema(exclude = True),
    update = extend_schema(exclude = True),
    partial_update = extend_schema(exclude = True),
)
class NoDocsViewSet( ViewSet ):
    pass
