from drf_spectacular.utils import extend_schema_serializer
from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.itam.models import (
    OperatingSystem,
)
from centurion_erp.itam.models import OperatingSystemVersion
from centurion_erp.itam.serializers.operatingsystem import (
    BaseSerializer as OperatingSystemBaseSerializer
)



@extend_schema_serializer(component_name = 'OperatingSystemVersionBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )


    url = serializers.SerializerMethodField('my_url')

    def my_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = OperatingSystemVersion

        fields = '__all__'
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


@extend_schema_serializer(component_name = 'OperatingSystemVersionModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):


    class Meta:

        model = OperatingSystemVersion

        fields =  [
             'id',
            'organization',
            'display_name',
            'name',
            'operating_system',
            'model_notes',
            'created',
            'modified',
            '_urls',
        ]

        read_only_fields = [
            'id',
            'organization',
            'display_name',
            'created',
            'modified',
            '_urls',
        ]



    def is_valid(self, *, raise_exception=False):

        is_valid = super().is_valid(raise_exception=raise_exception)

        if 'view' in self._context:

            if 'operating_system_id' in self._context['view'].kwargs:

                operating_system = OperatingSystem.objects.get(id=self._context['view'].kwargs['operating_system_id'])

                self.validated_data['operating_system'] = operating_system
                self.validated_data['organization'] = operating_system.organization

        return is_valid



@extend_schema_serializer(component_name = 'OperatingSystemVersionViewSerializer')
class ViewSerializer(ModelSerializer):

    operating_system = OperatingSystemBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )

