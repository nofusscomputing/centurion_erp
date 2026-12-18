from rest_framework import serializers

from drf_spectacular.utils import extend_schema_serializer

from api.serializers import common

from access.serializers.organization import TenantBaseSerializer

from cohort.models import (
    Event
)
from cohort.serializers.job import (
    BaseSerializer as CohortJobBaseSerializer
)

from itam.serializers.assetbase_itasset import (
    BaseSerializer as ITAssetBaseSerializer
)



@extend_schema_serializer(component_name = 'CohortEventBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):


    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.SerializerMethodField('get_url')

    def get_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = Event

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



@extend_schema_serializer(component_name = 'CohortEventViewSerializer')
class ViewSerializer(
    common.CommonReadOnlyModelSerializer,
    common.CommonModelSerializer,
    BaseSerializer
):
    """AuditHistory Base View Model"""

    class Meta:

        model = Event

        fields = '__all__'

        read_only_fields = []



    job = CohortJobBaseSerializer( many = False, read_only = True )

    host = ITAssetBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )

    parent = BaseSerializer( many = False, read_only = True )
