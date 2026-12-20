from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiResponse

from centurion_erp.api.viewsets.common.tenancy import ModelViewSet

from centurion_erp.assistance.serializers.knowledge_base import (    # pylint: disable=W0611:unused-import
    KnowledgeBase,
    KnowledgeBaseModelSerializer,
    KnowledgeBaseViewSerializer
)



@extend_schema_view(
    create=extend_schema(
        summary = 'Create a knowledge base article',
        description='',
        responses = {
            200: OpenApiResponse(
                description='Already exists',
                response = KnowledgeBaseViewSerializer
            ),
            201: OpenApiResponse(description='Created', response=KnowledgeBaseViewSerializer),
            # 400: OpenApiResponse(description='Validation failed.'),
            403: OpenApiResponse(description='User is missing add permissions'),
        }
    ),
    destroy = extend_schema(
        summary = 'Delete a knowledge base article',
        description = '',
        responses = {
            204: OpenApiResponse(description=''),
            403: OpenApiResponse(description='User is missing delete permissions'),
        }
    ),
    list = extend_schema(
        summary = 'Fetch all knowledge base articles',
        description='',
        responses = {
            200: OpenApiResponse(description='', response=KnowledgeBaseViewSerializer),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    retrieve = extend_schema(
        summary = 'Fetch a single knowledge base article',
        description='',
        responses = {
            200: OpenApiResponse(description='', response=KnowledgeBaseViewSerializer),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    update = extend_schema(exclude = True),
    partial_update = extend_schema(
        summary = 'Update a knowledge base article',
        description = '',
        responses = {
            200: OpenApiResponse(description='', response=KnowledgeBaseViewSerializer),
            # 201: OpenApiResponse(description='Created', response=OrganizationViewSerializer),
            # # 400: OpenApiResponse(description='Validation failed.'),
            403: OpenApiResponse(description='User is missing change permissions'),
        }
    ),
)
class ViewSet( ModelViewSet ):

    filterset_fields = [
        'organization',
        'category',
        'target_user',
        'target_team',
        'responsible_user',
        'responsible_teams',
        'public',
    ]

    search_fields = [
        'title',
        'summary',
        'content',
    ]

    model = KnowledgeBase

    view_description = 'Information Management Knowledge Base Article(s)'


    def get_serializer_class(self):

        if (
            self.action == 'list'
            or self.action == 'retrieve'
        ):

            self.serializer_class = globals()[str( self.model._meta.verbose_name).replace(' ' , '') + 'ViewSerializer']

        else:

            self.serializer_class = globals()[str( self.model._meta.verbose_name).replace(' ' , '') + 'ModelSerializer']


        return self.serializer_class

