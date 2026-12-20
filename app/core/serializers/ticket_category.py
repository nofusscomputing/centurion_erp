from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.core.models.ticket.ticket_category import TicketCategory



class TicketCategoryBaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )


    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_ticketcategory-detail", format="html"
    )

    class Meta:

        model = TicketCategory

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


class TicketCategoryModelSerializer(
    common.CommonModelSerializer,
    TicketCategoryBaseSerializer
):


    class Meta:

        model = TicketCategory

        fields = '__all__'

        read_only_fields = [
            'id',
            'display_name',
            'created',
            'modified',
            '_urls',
        ]


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        if 'view' in self._context:

            if(
                self._context['view'].action == 'partial_update'
                or self._context['view'].action == 'update'
            ):

                self.fields['parent'].queryset = self.fields['parent'].queryset.exclude(
                    id = int(self._context['view'].kwargs['pk'])
                )


    def validate(self, attrs) -> bool:

        if self.instance:

            if 'parent' in attrs:

                if int(attrs['parent'].id) == self.instance.pk:

                    raise serializers.ValidationError(
                        detail = {
                            'parent': 'Cant set self as parent category'
                        },
                        code = 'parent_not_self'
                    )

        attrs = super().validate( attrs = attrs )

        return attrs



class TicketCategoryViewSerializer(TicketCategoryModelSerializer):

    organization = TenantBaseSerializer(many=False, read_only=True)
