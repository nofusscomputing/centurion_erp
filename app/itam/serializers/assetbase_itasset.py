import json

from drf_spectacular.utils import extend_schema_serializer

from rest_framework.reverse import reverse
from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.core.fields.icon import IconField

from centurion_erp.itam.models import ITAsset

from .assetbase_itamassetbase import (
    ModelSerializer as ITAssetModelSerializer,
    BaseSerializer as ITAMAssetBaseBaseSerializer
)
from .device_type import DeviceTypeBaseSerializer
from .itassetmodel import (
    BaseSerializer as ITAssetModelBaseSerializer
)



@extend_schema_serializer(component_name = 'ITAssetBaseSerializer')
class BaseSerializer(ITAMAssetBaseBaseSerializer):
    """Base Ticket Model"""


    class Meta:

        model = ITAsset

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



@extend_schema_serializer(component_name = 'ITAssetModelSerializer')
class ModelSerializer(
    ITAssetModelSerializer,
):


    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item )

        get_url.update({

            'connections': reverse(
                viewname = 'v2:_api_itassetrelationships-list',
                request = None,
                kwargs = {
                    'model_name': item._meta.model_name,
                    'model_id': item.pk,
                    'related_model_name': 'connections',
                }
            ),

            'device_model': reverse("v2:_api_itassetmodel-list", request = None),
            'device_type': reverse("v2:_api_devicetype-list", request = None),
            'external_links': reverse("v2:_api_externallink-list", request = None) + '?devices=true',
            'operating_system': reverse(
                viewname = "v2:_api_itassetoperatingsystem-list",
                request = None,
                kwargs={
                    'model_name': item._meta.model_name,
                    'model_id': item.pk,
                    'related_model_name': 'operating_system',
                }
            ),
            'service': reverse("v2:_api_v2_service_device-list", request = None, kwargs={'device_id': item.pk}),
            'software': reverse(
                viewname = "v2:_api_itassetsoftware-list",
                request = None,
                kwargs={
                    'model_name': item._meta.model_name,
                    'model_id': item.pk,
                    'related_model_name': 'software',
                }
            ),
        })


        return get_url

    asset_type = DeviceTypeBaseSerializer( source = 'device_model.device_type', read_only = True)

    context = serializers.SerializerMethodField('get_cont')

    def get_cont(self, item) -> dict:

        from django.core.serializers import serialize

        device = json.loads(serialize('json', [item]))

        fields = device[0]['fields']

        fields.update({'id': device[0]['pk']})

        context: dict = {}

        return context


    parent_asset = BaseSerializer(
        help_text = 'The asset that this asset is connected to or a part of.',
        source = 'get_parent_asset',
        read_only = True,
        many = False,
        label = 'Parent Asset'
    )


    def get_fields(self) -> dict:
        """Dynamic fields

        Only fields that are marked as required in the device model are to be
        shown to the user. Otherwise keep the fields as `null` and un-editable.
        """

        fields = super().get_fields()

        if self.context.get('view', None):

            if self.context['view'].action in [
                'create',
                'metadata',
                'retrieve',
                'partial_update',
                'update',
            ]:

                if(
                    self.context['view'].action == 'metadata'
                    and self.context['view'].kwargs.get('pk', None)
                ):

                    self.instance = self.Meta.model.objects.get(
                        pk = int(self.context['view'].kwargs['pk'])
                    )

                if getattr(self.instance, 'device_model', False):

                    for mandatory_field in [
                        'imei',
                        'mac_address',
                        'puk',
                        'puk_pin',
                        'serial_number',
                    ]:

                        if not getattr(self.instance.device_model, mandatory_field, False):

                            fields.pop(mandatory_field, None)

                        elif(
                            getattr(self.instance.device_model, mandatory_field, False)
                            and self.context['view'].action == 'metadata'
                        ):

                            fields[mandatory_field].allow_blank = False
                            fields[mandatory_field].required = True


        return fields


    rendered_config = serializers.JSONField(source='get_configuration', read_only=True)

    def get_rendered_config(self, item) -> dict:

        return item.get_configuration(0)


    status_icon = IconField(read_only = True, label='')

    # connections = ITAssetRelationshipsModelSerializer( many = True )

    class Meta:

        model = ITAsset

        fields = ITAssetModelSerializer.Meta.fields + [
            'id',
            'display_name',
            'organization',
            'model_notes',
            'asset_number',
            'serial_number',
            'created',
            'modified',
            '_urls',


            'status_icon',
            'name',
            'asset_type',
            'uuid',
            'imei',
            'mac_address',
            'puk',
            'puk_pin',
            'device_model',
            'config',
            'rendered_config',
            'inventorydate',
            'is_virtual',
            # 'connections',
            'context',

            'parent_asset',
        ]

        read_only_fields = [
            'id',
            'asset_type',
            'context',
            'display_name',
            'inventorydate',
            'rendered_config',
            'created',
            'modified',
            '_urls',
        ]



@extend_schema_serializer(component_name = 'ITAssetViewSerializer')
class ViewSerializer(ModelSerializer):

    # connections = ITAssetRelationshipsBaseSerializer( many = True, read_only = True )

    device_model = ITAssetModelBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )
