from django.apps import apps

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from core.serializers.modelticket import (    # pylint: disable=W0611:unused-import
    BaseSerializer,
    ModelSerializer as ModelTicketModelSerializer,
    ViewSerializer as ModelTicketViewSerializer,
)



@extend_schema_serializer(component_name = 'TenantTicketModelSerializer')
class ModelSerializer(
    ModelTicketModelSerializer
):


    class Meta:

        model = apps.get_model(app_label = 'access', model_name = 'ModelLinkedtoTicket')

        fields = [
            'id',
            'organization',
            'display_name',
            'content_type',
            'model',
            'ticket',
            'created',
            'modified',
            '_urls',
        ]

        read_only_fields = [
            'id',
            'organization',
            'display_name',
            'content_type',
            'created',
            'modified',
            '_urls',
        ]




@extend_schema_serializer(component_name = 'TenantTicketViewSerializer')
class ViewSerializer(
    ModelTicketViewSerializer,
    ModelSerializer,
):
    """TenantTicket Base View Model"""
    pass
