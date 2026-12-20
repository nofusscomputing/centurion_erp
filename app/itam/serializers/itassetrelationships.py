from django.apps import apps
from drf_spectacular.utils import extend_schema_serializer

from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer
from centurion_erp.access.serializers.entity_company import (
    BaseSerializer as CompanyBaseSerializer,
)

from centurion_erp.api.serializers import common

from centurion_erp.itam.models import ITAssetRelationships

from centurion_erp.itam.serializers.itassetmodel import (
    BaseSerializer as DeviceModelBaseSerializer
)
from .assetbase_itasset import (
    BaseSerializer as DeviceBaseSerializer
)
from .device_type import DeviceTypeBaseSerializer


@extend_schema_serializer(component_name = 'ITAssetRelationshipsBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )


    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_devicemodel-detail", format="html"
    )

    class Meta:

        model = ITAssetRelationships

        fields = [
            'id',
            'display_name',
            'name',
            'url',
        ]

        read_only_fields = [
            'id',
            'display_name',
            'name',
            'url',
        ]


@extend_schema_serializer(component_name = 'ITAssetRelationshipsModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):



    def get_fields(self):
        """Dynamic fields.

        Depending on where the connection is, only show fields relevant to that
        model.
        """

        fields = super().get_fields()

        if 'view' in self.context:

            viewset_model = self.context['view'].kwargs.get('model_name', '')

            if viewset_model == 'itasset':

                fields.pop('parent_asset_model', None)
                fields.pop('parent', None)
                fields['child_asset_model'].read_only = True


            elif viewset_model == 'itassetmodel':

                fields.pop('parent_asset_model', None)
                fields.pop('parent', None)
                fields.pop('child', None)


        return fields



    class Meta:

        model = ITAssetRelationships

        fields =  [
            'id',
            'name',
            'parent_asset_model',
            'parent',
            'asset_type',
            'child_asset_model',
            'child',
            '_urls',
        ]

        read_only_fields = [
            'id',
            '_urls',
        ]



    def validate(self, attrs) -> bool:

        if(
            self.context['view'].action == 'create'
            and self.context['view'].kwargs.get('model_name', '') == 'itassetmodel'
        ):

            attrs['parent_asset_model_id'] = int(self.context['view'].kwargs['model_id'])

        elif(
            self.context['view'].action == 'create'
            and self.context['view'].kwargs.get('model_name', '') == 'itasset'
        ):

            asset_model = apps.get_model(
                app_label = 'itam',
                model_name = 'itasset'
            )

            attrs['parent'] = asset_model.objects.get(
                id = int(self.context['view'].kwargs['model_id'])
            )
            attrs['parent_asset_model_id'] = attrs['parent'].device_model


        attrs = super().validate( attrs = attrs )


        return attrs



@extend_schema_serializer(component_name = 'ITAssetRelationshipsViewSerializer')
class ViewSerializer(ModelSerializer):

    asset_type = DeviceTypeBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )

    parent_asset_model = DeviceModelBaseSerializer( many = False, read_only = True )

    parent = DeviceBaseSerializer( many = False, read_only = True )

    child_asset_model = DeviceModelBaseSerializer( many = False, read_only = True )

    child = DeviceBaseSerializer( many = False, read_only = True )

