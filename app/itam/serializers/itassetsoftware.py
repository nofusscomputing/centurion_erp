from drf_spectacular.utils import extend_schema_serializer

from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.core import exceptions as centurion_exception
from centurion_erp.core.fields.badge import BadgeField

from centurion_erp.itam.models import (
    ITAsset,
    ITAssetSoftware
)
from centurion_erp.itam.serializers.assetbase_itasset import (
    BaseSerializer as ITAssetBaseSerializer
)
from centurion_erp.itam.serializers.software import (    # pylint: disable=W0611:unused-import
    Software,
    BaseSerializer as SoftwareBaseSerializer
)
from centurion_erp.itam.serializers.software_category import SoftwareCategoryBaseSerializer
from centurion_erp.itam.serializers.softwareversion import (
    BaseSerializer as SoftwareVersionBaseSerializer
)



@extend_schema_serializer(component_name = 'ITAssetSoftwareBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )


    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_devicesoftware-detail", format="html"
    )


    class Meta:

        model = ITAssetSoftware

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



@extend_schema_serializer(component_name = 'ITAssetSoftwareModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):


    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item )

        del get_url['knowledge_base']

        return get_url



    action_badge = BadgeField(label='Action')

    category = SoftwareCategoryBaseSerializer(
        many=False,
        read_only=True,
        source='software.category'
    )


    class Meta:

        model = ITAssetSoftware

        fields =  [
            'id',
            'it_asset',
            'software',
            'category',
            'action',
            'action_badge',
            'version',
            'installedversion',
            'installed',
            '_urls',
        ]

        read_only_fields = [
            'id',
            'category',
            'installed',
            'installedversion',
            '_urls',
        ]


    def validate(self, attrs):


        if 'view' in self._context:

            if 'pk' in self._context['view'].kwargs:

                itasset = ITAsset.objects.get(
                    id = int(self._context['view'].kwargs['model_id'])
                )

                attrs['it_asset'] = itasset


        if(
            ( not attrs.get('it_asset_id') and not attrs.get('it_asset') )
            and not getattr(self.instance, 'it_asset', None)
        ):

            raise centurion_exception.ValidationError(
                detail = {
                    'it_asset': 'This field is required'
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

        attrs = super().validate( attrs = attrs)

        return attrs



@extend_schema_serializer(component_name = 'ITAssetSoftwareViewSerializer')
class ViewSerializer(ModelSerializer):

    it_asset = ITAssetBaseSerializer(many=False, read_only=True)

    installedversion = SoftwareVersionBaseSerializer(many=False, read_only=True)

    organization = TenantBaseSerializer(many=False, read_only=True)

    software = SoftwareBaseSerializer(many=False, read_only=True)

    version = SoftwareVersionBaseSerializer(many=False, read_only=True)
