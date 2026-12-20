from django.contrib.auth import get_user_model
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiResponse

from centurion_erp.api.viewsets.common.authenticated import AuthUserReadOnlyModelViewSet

from centurion_erp.centurion.serializers.user import (
    UserBaseSerializer
)



@extend_schema_view(
    list = extend_schema(
        summary = 'Fetch all users',
        description='',
        responses = {
            200: OpenApiResponse(description='', response=UserBaseSerializer),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
    retrieve = extend_schema(
        summary = 'Fetch a single user',
        description='',
        responses = {
            200: OpenApiResponse(description='', response=UserBaseSerializer),
            403: OpenApiResponse(description='User is missing view permissions'),
        }
    ),
)
class ViewSet(
    AuthUserReadOnlyModelViewSet
):


    filterset_fields = [
        'username',
        'first_name',
        'last_name',
        'is_active'
    ]

    model = get_user_model()

    search_fields = [
        'username',
        'first_name',
        'last_name',
    ]

    view_description = 'Centurion Users'


    def get_serializer_class(self):

        return UserBaseSerializer

    def get_view_name(self):

        if self.detail:

            return 'User'
        
        return 'Users'
