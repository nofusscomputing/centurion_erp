from drf_spectacular.utils import extend_schema_serializer

from rest_framework.reverse import reverse
from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer
from centurion_erp.access.serializers.entity_company import (
    BaseSerializer as CompanyBaseSerializer,
)

from centurion_erp.api.serializers import common

from centurion_erp.itam.models import Software
from centurion_erp.itam.serializers.software_category import SoftwareCategoryBaseSerializer



@extend_schema_serializer(component_name = 'SoftwareBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_software-detail", format="html"
    )

    class Meta:

        model = Software

        fields = [
            'id',
            'display_name',
            'name',
            'url'
        ]

        read_only_fields = [
            'id',
            'display_name',
            'name',
            'url'
        ]


@extend_schema_serializer(component_name = 'SoftwareModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):


    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item )

        get_url.update({
            'external_links': reverse("v2:_api_externallink-list", request = None) + '?software=true',
            'feature_flagging': reverse(
                "v2:_api_softwareenablefeatureflag-list",
                kwargs={'software_id': item.pk},
                request = None
            ) + '',
            'installations': reverse(
                viewname = "v2:_api_v2_software_installs-list",
                request = None,
                kwargs = {
                    'model_name': 'software',
                    'model_id': item.pk
                }
            ),
            'services': 'ToDo',
            'version': reverse(
                "v2:_api_softwareversion-list",
                request = None,
                kwargs={
                    'software_id': item.pk
                }
            ),
        })

        if item.publisher:

            get_url.update({
                'publisher': item.publisher.get_url( many = False ),
            })


        return get_url



    def get_rendered_config(self, item) -> dict:

        return item.get_configuration(0)


    class Meta:

        model = Software

        fields = '__all__'

        fields =  [
             'id',
            'organization',
            'publisher',
            'display_name',
            'name',
            'category',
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



@extend_schema_serializer(component_name = 'SoftwareViewSerializer')
class ViewSerializer(ModelSerializer):

    category = SoftwareCategoryBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )

    publisher = CompanyBaseSerializer( many = False, read_only = True )
