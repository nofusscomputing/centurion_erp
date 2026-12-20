from rest_framework import serializers

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.api.serializers import common

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.centurion.serializers.content_type import (
    ContentTypeBaseSerializer
)
from centurion_erp.centurion.serializers.user import UserBaseSerializer

from centurion_erp.core.models.audit import CenturionAudit



@extend_schema_serializer(component_name = 'CenturionAuditBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):


    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.SerializerMethodField('get_url')

    def get_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = CenturionAudit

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



@extend_schema_serializer(component_name = 'CenturionAuditModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):
    """AuditHistory Base Model"""


    class Meta:

        model = CenturionAudit

        # fields = '__all__'

        fields = [
            'id',
            'organization',
            'display_name',
            'content_type',
            'before',
            'after',
            'action',
            'user',
            'created',
            '_urls',
        ]

        read_only_fields = fields



@extend_schema_serializer(component_name = 'CenturionAuditViewSerializer')
class ViewSerializer(ModelSerializer):
    """AuditHistory Base View Model"""

    content_type = ContentTypeBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )

    user = UserBaseSerializer( many = False, read_only = True )
