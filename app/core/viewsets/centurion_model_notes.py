import importlib

from django.apps import apps
from django.core.exceptions import FieldDoesNotExist

from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiResponse,
    PolymorphicProxySerializer
)

from centurion_erp.api.viewsets.common.tenancy import SubModelViewSet_ReWrite

from centurion_erp.core.models.centurion_notes import CenturionModelNote



def spectacular_request_serializers( serializer_type = 'Model'):

    serializers: dict = {}


    for model in apps.get_models():

        if issubclass(model, CenturionModelNote):

            serializer_name =  'centurionmodelnote'

            if model != CenturionModelNote:

                serializer_name += '_' + str(model._meta.model_name).replace('centurionmodelnote', '')

                serializer_module = importlib.import_module(
                    'centurion_erp.' + model._meta.app_label + '.serializers.' + str(
                        serializer_name
                    )
                )

                serializers.update({
                    str(model._meta.verbose_name).lower().replace(' ', '_'): getattr( \
                        serializer_module, serializer_type + 'Serializer')
                })

    return serializers



@extend_schema_view(
    create = extend_schema(
        summary = 'Add a note to a Model',
        description = '',
        parameters = [
            OpenApiParameter(
                name = 'app_label',
                description = 'Enter the note model app_label.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the note model type.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_id',
                description = 'Enter the note model id.',
                location = OpenApiParameter.PATH,
                type = int,
                required = True,
                allow_blank = False,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'CenturionModelNoteModelSerializer',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            201: OpenApiResponse(
                description = 'created',
                response = PolymorphicProxySerializer(
                    component_name = 'CenturionModelNoteViewSerializer',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = False,
                )
            ),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    destroy = extend_schema(
        summary = 'Delete a note',
        description = '',
        responses = {
            204: OpenApiResponse(description = '', response = {} ),
            403: OpenApiResponse(description = 'User is missing delete permissions'),
        }
    ),
    list = extend_schema(
        summary = 'Fetch all notes',
        description='.',
        parameters = [
            OpenApiParameter(
                name = 'app_label',
                description = 'Enter the note model app_label.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the note model type.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_id',
                description = 'Enter the note model id.',
                location = OpenApiParameter.PATH,
                type = int,
                required = True,
                allow_blank = False,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'CenturionModelNoteModelSerializer',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = True,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'CenturionModelNoteViewSerializer',
                    serializers = spectacular_request_serializers( 'View' ),
                    resource_type_field_name = None,
                    many = True,
                )
            ),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    retrieve = extend_schema(
        summary = 'Fetch a single note',
        description='.',
        parameters = [
            OpenApiParameter(
                name = 'app_label',
                description = 'Enter the note model app_label.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the note model type.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_id',
                description = 'Enter the note model id.',
                location = OpenApiParameter.PATH,
                type = int,
                required = True,
                allow_blank = False,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'CenturionModelNoteModelSerializer',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'CenturionModelNoteViewSerializer',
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
        summary = 'Update a note',
        description = '',
        parameters = [
            OpenApiParameter(
                name = 'app_label',
                description = 'Enter the note model app_label.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_name',
                description = 'Enter the note model type.',
                location = OpenApiParameter.PATH,
                type = str,
                required = True,
                allow_blank = False,
            ),
            OpenApiParameter(
                name = 'model_id',
                description = 'Enter the note model id.',
                location = OpenApiParameter.PATH,
                type = int,
                required = True,
                allow_blank = False,
            ),
        ],
        request = PolymorphicProxySerializer(
            component_name = 'CenturionModelNoteModelSerializer',
            serializers = spectacular_request_serializers(),
            resource_type_field_name = None,
            many = False,
        ),
        responses = {
            200: OpenApiResponse(
                description='',
                response = PolymorphicProxySerializer(
                    component_name = 'CenturionModelNoteViewSerializer',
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
    SubModelViewSet_ReWrite
):

    base_model = CenturionModelNote

    filterset_fields = [
        'content_type',
        'organization',
        'created_by',
        'modified_by',
    ]

    model_kwarg = 'model_name'

    model_suffix = 'centurionmodelnote'


    @property
    def parent_model(self):

        try:

            model = self.model._meta.get_field('model').related_model

            return model

        except FieldDoesNotExist:
            
            return None


    parent_model_pk_kwarg = 'model_id'

    search_fields = [
        'body',
    ]

    view_description = 'Centurion Model Notes'


    def get_serializer_class(self):

        serializer_name = self.model._meta.model_name

        if self.model._meta.model_name != self.base_model._meta.model_name:

            if str(serializer_name).endswith('centurionmodelnote'):
                serializer_name = str(serializer_name)[0:-18]

            serializer_name = f"{self.model()._base_model._meta.model_name}_{serializer_name}"


        serializer_module = importlib.import_module(
            'centurion_erp.' + self.model._meta.app_label + '.serializers.' + str(
                serializer_name
            )
        )

        if (
            self.action == 'list'
            or self.action == 'retrieve'
        ):

            self.serializer_class = getattr(serializer_module, 'ViewSerializer')


        else:

            self.serializer_class = getattr(serializer_module, 'ModelSerializer')


        return self.serializer_class



@extend_schema_view( # prevent duplicate documentation of both /access/entity endpoints
    create = extend_schema(exclude = True),
    destroy = extend_schema(exclude = True),
    list = extend_schema(exclude = True),
    retrieve = extend_schema(exclude = True),
    update = extend_schema(exclude = True),
    partial_update = extend_schema(exclude = True),
)
class NoDocsViewSet( ViewSet ):
    pass
