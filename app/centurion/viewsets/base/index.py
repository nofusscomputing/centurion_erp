from drf_spectacular.utils import extend_schema

from rest_framework.response import Response
from rest_framework.reverse import reverse

from centurion_erp.api.viewsets.common.authenticated import IndexViewset



@extend_schema(exclude = True)
class Index(IndexViewset):

    allowed_methods: list = [
        'GET',
        'OPTIONS'
    ]

    view_description = "Base Objects"

    view_name = "Base"


    def list(self, request, pk=None):

        return Response(
            {
                "content_type": reverse('v2:_api_v2_content_type-list', request = None),
                "groups": reverse('v2:_api_group-list', request = None),
                "permission": reverse('v2:_api_permission-list', request = None),
                "user": reverse('v2:_api_user-list', request = None)
            }
        )
