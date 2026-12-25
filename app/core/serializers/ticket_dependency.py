from drf_spectacular.utils import extend_schema_serializer

from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.core.fields.icon import IconField
from centurion_erp.core.serializers.ticketbase import BaseSerializer as TicketBaseSerializer

from centurion_erp.core import fields as centurion_field
from centurion_erp.core.models.ticket_dependencies import TicketDependency



@extend_schema_serializer(component_name = 'TicketDependencyBaseSerializer')
class BaseSerializer(
    serializers.ModelSerializer
):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.SerializerMethodField('get_url')

    def get_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = TicketDependency

        fields = [
            'id',
            'display_name',
            'title',
            'url',
        ]

        read_only_fields = [
            'id',
            'display_name',
            'title',
            'url',
        ]



@extend_schema_serializer(component_name = 'TicketDependencyModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer
):

    display_name = centurion_field.MarkdownField(
        source='__str__', required = False, read_only= True
    )


    def get_url(self, item) -> dict:

        return {
            '_self': item.get_url(),
        }


    how_related_icon = IconField(read_only = True, label='')


    class Meta:

        model = TicketDependency

        fields =  [
            'id',
            'display_name',
            'dependent_ticket',
            'ticket',
            'how_related',
            'how_related_icon',
            'user',
            'organization',
            '_urls',
        ]

        read_only_fields = [
             'id',
            'display_name',
            'how_related_icon',
            '_urls',
        ]



@extend_schema_serializer(component_name = 'TicketDependencyViewSerializer')
class ViewSerializer(ModelSerializer):

    ticket = TicketBaseSerializer()

    organization = TenantBaseSerializer(many=False, read_only=True)

    dependent_ticket = TicketBaseSerializer()
