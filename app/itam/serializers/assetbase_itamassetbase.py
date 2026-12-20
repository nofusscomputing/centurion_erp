from rest_framework import serializers

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.accounting.serializers.assetbase import (
    BaseSerializer,
    ModelSerializer as AssetBaseModelSerializer, 
    ViewSerializer as AssetBaseViewSerializer,
)

from centurion_erp.itam.models.itam_asset_base import ITAMAssetBase



@extend_schema_serializer(component_name = 'ITAMAssetBaseModelSerializer')
class ModelSerializer(
    AssetBaseModelSerializer,
    BaseSerializer
):
    """IT Asset Base Model"""


    class Meta:

        model = ITAMAssetBase

        fields = [
            'id',
            'display_name',
            'organization',
            'model_notes',
            'asset_number',
            'serial_number',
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



    def validate(self, attrs):

        attrs = super().validate( attrs )

        return attrs


    def is_valid(self, raise_exception = False):

        is_valid = super().is_valid( raise_exception = raise_exception )

        return is_valid



@extend_schema_serializer(component_name = 'ITAMAssetBaseViewSerializer')
class ViewSerializer(
    AssetBaseViewSerializer,
    ModelSerializer
):
    """IT Asset Base View Model"""

    organization = TenantBaseSerializer(many=False, read_only=True)
