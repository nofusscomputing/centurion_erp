from rest_framework import serializers
from rest_framework.reverse import reverse

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.core import exceptions as centurion_exception
from centurion_erp.core.fields.badge import BadgeField

from centurion_erp.itam.models.device import Device, DeviceSoftware
from centurion_erp.itam.serializers.device import DeviceBaseSerializer
from centurion_erp.itam.serializers.software import (
    Software,
    BaseSerializer as SoftwareBaseSerializer
)
from centurion_erp.itam.serializers.software_category import SoftwareCategoryBaseSerializer
from centurion_erp.itam.serializers.softwareversion import (
    BaseSerializer as SoftwareVersionBaseSerializer
)



class DeviceSoftwareBaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )


    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_devicesoftware-detail", format="html"
    )


    class Meta:

        model = DeviceSoftware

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


class DeviceSoftwareModelSerializer(
    common.CommonModelSerializer,
    DeviceSoftwareBaseSerializer
):


    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item )

        # del get_url['history']

        del get_url['knowledge_base']

        if 'view' in self._context:

            if 'software_id' in self._context['view'].kwargs:

                get_url.update({
                    '_self': reverse("v2:_api_v2_software_installs-detail", request = None, kwargs = {
                        'software_id': item.software.pk,
                        'pk': item.pk
                    } )
                })

            elif 'device_id' in self._context['view'].kwargs:

                get_url.update({
                    '_self': item.get_url()
                })

        return get_url



    action_badge = BadgeField(label='Action')

    category = SoftwareCategoryBaseSerializer(many=False, read_only=True, source='software.category')


    class Meta:

        model = DeviceSoftware

        fields =  [
             'id',
            'organization',
            'device',
            'software',
            'category',
            'action',
            'action_badge',
            'version',
            'installedversion',
            'installed',
            'created',
            'modified',
            '_urls',
        ]

        read_only_fields = [
            'id',
            'category',
            'device',
            'installed',
            'installedversion',
            'organization',
            'created',
            'modified',
            '_urls',
        ]


    def validate(self, attrs):


        if 'view' in self._context:

            if 'device_id' in self._context['view'].kwargs:

                device = Device.objects.get(id=self._context['view'].kwargs['device_id'])

                attrs['device'] = device
                attrs['organization'] = device.organization

            if 'software_id' in self._context['view'].kwargs:

                software = Software.objects.get(id=int(self._context['view'].kwargs['software_id']))

                attrs['software'] = software

                if 'device' in attrs:

                    attrs['organization'] = attrs['device'].organization


        if(
            not attrs.get('device')
            and not getattr(self.instance, 'device', None)
        ):

            raise centurion_exception.ValidationError(
                detail = {
                    'device': 'This field is required'
                },
                code =  'required'
            )


        if(
            not attrs.get('software')
            and not getattr(self.instance, 'software', None)
        ):

            raise centurion_exception.ValidationError(
                detail = {
                    'software': 'This field is required',
                },
                code =  'required'
            )

        attrs = super().validate( attrs = attrs )

        return attrs




class SoftwareInstallsModelSerializer(
    DeviceSoftwareModelSerializer
):


    class Meta( DeviceSoftwareModelSerializer.Meta ):

        read_only_fields = [
            'id',
            'category',
            'software',
            'installed',
            'installedversion',
            'organization',
            'created',
            'modified',
            '_urls',

        ]



class DeviceSoftwareViewSerializer(DeviceSoftwareModelSerializer):

    device = DeviceBaseSerializer(many=False, read_only=True)

    installedversion = SoftwareVersionBaseSerializer(many=False, read_only=True)

    organization = TenantBaseSerializer(many=False, read_only=True)

    software = SoftwareBaseSerializer(many=False, read_only=True)

    version = SoftwareVersionBaseSerializer(many=False, read_only=True)

