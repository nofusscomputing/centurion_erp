from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.itam.models import DeviceType



class DeviceTypeBaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_devicetype-detail", format="html"
    )

    class Meta:

        model = DeviceType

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


class DeviceTypeModelSerializer(
    common.CommonModelSerializer,
    DeviceTypeBaseSerializer
):


    class Meta:

        model = DeviceType

        fields =  [
             'id',
            'display_name',
            'organization',
            'name',
            'model_notes',
            'created',
            'modified',
            '_urls',
        ]

        read_only_fields = [
            'id',
            'display_name',
            'inventorydate',
            'created',
            'modified',
            '_urls',
        ]



class DeviceTypeViewSerializer(DeviceTypeModelSerializer):

    organization = TenantBaseSerializer(many=False, read_only=True)

