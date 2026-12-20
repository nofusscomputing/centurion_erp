from rest_framework import serializers

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.api.serializers import common

from centurion_erp.centurion.models.meta import ClusterAuditHistory # pylint: disable=E0401:import-error disable=E0611:no-name-in-module

from centurion_erp.core.serializers.centurionaudit import (
    BaseSerializer,
    ViewSerializer as AuditHistoryViewSerializer
)




@extend_schema_serializer(component_name = 'ClusterAuditHistoryModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):
    """Git Group Audit History Base Model"""


    class Meta:

        model = ClusterAuditHistory

        fields = [
            'id',
            'organization',
            'display_name',
            'content_type',
            'model',
            'before',
            'after',
            'action',
            'user',
            'created',
            '_urls',
        ]

        read_only_fields = fields



@extend_schema_serializer(component_name = 'ClusterAuditHistoryViewSerializer')
class ViewSerializer(
    ModelSerializer,
    AuditHistoryViewSerializer,
):
    """Git Group Audit History Base View Model"""
    pass
