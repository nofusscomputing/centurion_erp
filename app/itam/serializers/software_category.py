from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.itam.models import SoftwareCategory



class SoftwareCategoryBaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_softwarecategory-detail", format="html"
    )

    class Meta:

        model = SoftwareCategory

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


class SoftwareCategoryModelSerializer(
    common.CommonModelSerializer,
    SoftwareCategoryBaseSerializer
):


    def get_rendered_config(self, item) -> dict:

        return item.get_configuration(0)


    class Meta:

        model = SoftwareCategory

        fields = '__all__'

        fields =  [
             'id',
            'organization',
            'display_name',
            'name',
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



class SoftwareCategoryViewSerializer(SoftwareCategoryModelSerializer):

    organization = TenantBaseSerializer( many = False, read_only = True )
