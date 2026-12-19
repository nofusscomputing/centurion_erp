from django.apps import apps

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from core.serializers.modelticket import (    # pylint: disable=W0611:unused-import
    BaseSerializer,
    ModelSerializer,
    ViewSerializer as ModelTicketViewSerializer,
)



@extend_schema_serializer(component_name = 'EntityTicketModelSerializer')
class ModelSerializer(
    ModelSerializer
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




@extend_schema_serializer(component_name = 'EntityTicketViewSerializer')
class ViewSerializer(
    ModelTicketViewSerializer,
    ModelSerializer,
):
    """EntityTicket Base View Model"""
    pass
