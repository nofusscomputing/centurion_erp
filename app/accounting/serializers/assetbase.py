from rest_framework import serializers
from rest_framework.reverse import reverse

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.accounting.models.asset_base import AssetBase

from centurion_erp.api.serializers import common



@extend_schema_serializer(component_name = 'AssetBaseBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):
    """Base Ticket Model"""


    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.SerializerMethodField('get_url')

    def get_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = AssetBase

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



@extend_schema_serializer(component_name = 'AssetBaseModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):
    """Ticket Base Model"""


    class Meta:

        model = AssetBase

        fields = [
            'id',
            'display_name',
            'organization',
            'asset_number',
            'serial_number',
            # 'status',
            # 'category',
            'model_notes',
            'created',
            'modified',
            '_urls',
        ]

        read_only_fields = [
            'id',
            'display_name',
            'created',
            'modified',
            '_urls',
        ]



    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item)


        if getattr(item, '_ticket_linkable', False):
            get_url['tickets'] = reverse(
                "v2:_api_modelticket_sub-list",
                request = None,
                kwargs = {
                    'app_label': 'accounting',
                    'model_name': item._base_model._meta.model_name,
                    'model_id': item.pk
                }
            )


        return get_url



    def validate(self, attrs):

        attrs = super().validate( attrs )

        return attrs


    def is_valid(self, raise_exception = False):

        is_valid = super().is_valid( raise_exception = raise_exception )

        return is_valid



@extend_schema_serializer(component_name = 'AssetBaseViewSerializer')
class ViewSerializer(ModelSerializer):
    """Ticket Base View Model"""

    organization = TenantBaseSerializer(many=False, read_only=True)
