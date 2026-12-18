from rest_framework import serializers

from drf_spectacular.utils import extend_schema_serializer

from api.serializers import common

from access.serializers.organization import TenantBaseSerializer

from centurion.serializers.user import UserBaseSerializer

from cohort.models import (
    Job
)



@extend_schema_serializer(component_name = 'CohortJobBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):


    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.SerializerMethodField('get_url')

    def get_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = Job

        fields = [
            'id',
            'display_name',
            'url',
        ]

        read_only_fields = [
            'id',
            'display_name',
            'url',
        ]



@extend_schema_serializer(component_name = 'CohortJobViewSerializer')
class ViewSerializer(
    common.CommonReadOnlyModelSerializer,
    common.CommonModelSerializer,
    BaseSerializer
):
    """AuditHistory Base View Model"""

    class Meta:

        model = Job

        fields = '__all__'

        read_only_fields = []


    launched_by = UserBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )
