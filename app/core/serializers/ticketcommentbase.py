import importlib

from rest_framework.reverse import reverse

from rest_framework import serializers

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.access.serializers.entity import BaseSerializer as EntityBaseSerializer
from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common
from centurion_erp.api.exceptions import UnknownTicketType


from centurion_erp.core import exceptions as centurion_exceptions
from centurion_erp.core import fields as centurion_field
from centurion_erp.core.models.ticket_comment_base import TicketCommentBase
from centurion_erp.core.serializers.ticketbase import BaseSerializer as TicketBaseBaseSerializer
from centurion_erp.core.serializers.ticket_comment_category import TicketCommentCategoryBaseSerializer



@extend_schema_serializer(component_name = 'TicketCommentBaseBaseSerializer')
class BaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.SerializerMethodField('get_url')

    def get_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = TicketCommentBase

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



@extend_schema_serializer(component_name = 'TicketCommentBaseModelSerializer')
class ModelSerializer(
    common.CommonModelSerializer,
    BaseSerializer,
):
    """Base class for Ticket Comment Model

    Args:
        TicketCommentBaseSerializer (class): Base class for ALL commment types.

    Raises:
        UnknownTicketType: Ticket type is undetermined.
    """


    def get_url(self, item) -> dict:

        if item.ticket:

            ticket_id = item.ticket.id

        else:

            raise UnknownTicketType()


        urls: dict = {
            '_self': item.get_url()
        }

        if item.id is not None and item.__class__._meta.model_name != 'ticketcommentsolution':

            if len(item.threads.all()) > 0:    # Only present threads URL when there are threads.

                urls.update({
                    'threads': reverse(
                        'API:_api_ticket_comment_base_sub_thread-list',
                        request = None,
                        kwargs={
                            'ticket_id': ticket_id,
                            'model_name': 'ticketcommentbase',
                            'parent_id': item.id
                        }
                    )
                })

        return urls


    body = centurion_field.MarkdownField( required = True )

    close_thread = serializers.BooleanField(
        default = False,
        help_text = 'Close this thread on submitting reply',
        label = 'Close Thread',
    )


    class Meta:

        model = TicketCommentBase

        fields = [
            'id',
            'organization',
            'parent',
            'ticket',
            'external_ref',
            'external_system',
            'category',
            'body',
            'close_thread',
            'private',
            'duration',
            'estimation',
            'template',
            'is_template',
            'source',
            'user',
            'is_closed',
            'date_closed',
            'created',
            'modified',
            '_urls',
        ]

        read_only_fields = [
            'id',

            #
            # Commented out as the metadata was not being populated.
            # ToDo: Unit test to confirm that this serializer is ONLY provided
            # to the metadata (HTTP/OPTIONS)
            #
            # 'parent',
            'external_ref',
            'external_system',
            # 'private',
            'duration',
            # # 'category',
            # 'template',
            # 'is_template',
            # 'source',
            # 'status',
            # 'responsible_user',
            # 'responsible_team',
            'user',
            # 'planned_start_date',
            # 'planned_finish_date',
            # 'real_start_date',
            # 'real_finish_date',
            'organization',
            # 'date_closed',
            'created',
            'modified',
            '_urls',
        ]



    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        if 'context' not in kwargs:
            return

        if getattr(kwargs['context'].get('view'), 'action', '') in ['create', 'partial_update', 'update']:

            self.fields.fields['parent'].write_only = True
            self.fields.fields['ticket'].write_only = True
            # self.fields.fields['user'].write_only = True

        if self.context.get('view', None) is not None:

            read_only_fields = [
                'id',

                #
                # Commented out as the metadata was not being populated.
                # ToDo: Unit test to confirm that this serializer is ONLY provided
                # to the metadata (HTTP/OPTIONS)
                #
                # 'parent',
                'external_ref',
                'external_system',
                # 'private',
                'duration',
                # # 'category',
                # 'template',
                # 'is_template',
                # 'source',
                # 'status',
                # 'responsible_user',
                # 'responsible_team',
                'user',
                # 'planned_start_date',
                # 'planned_finish_date',
                # 'real_start_date',
                # 'real_finish_date',
                'organization',
                # 'date_closed',
                'created',
                'modified',
                '_urls',
            ]

            if not self.context['view']._has_import:

                read_only_fields += [
                    'created',
                    'modified',
                    'organization'
                    'external_system',
                    'external_ref',
                    'duration',
                ]

            if(
                not self.context['view']._has_import
                and not self.context['view']._has_triage
            ):

                read_only_fields += [
                    'category',
                    'source',
                ]


            if(
                getattr(kwargs['context'].get('view'), 'action', '') in [ 'partial_update', 'update']
                and not (
                    self.context['view']._has_import
                    or self.context['view']._has_triage
                )
            ):

                self.fields.fields['private'].write_only = True


            self.Meta.read_only_fields = read_only_fields



    def to_representation(self, instance):
        """Dynamic Model De-serializer

        If the model in question is a sub-model, update and use its serializer.

        Args:
            instance (Model): The model to deserialize

        Returns:
            dict: Returns the data using the correct serializer for sub-models.
        """

        serializer_name = self.__class__.__name__
        
        serializer_model = instance.get_related_model()

        serializer_module = None

        if(
            (
                serializer_model._meta.object_name != self.Meta.model._meta.object_name
            )
            and serializer_model._is_submodel
            and self._context['view'].action in [ 'list', 'retrieve' ]
        ):    # Sub-model does not match serializer model

            serializer_module = (
                    'centurion_erp.' + 
                    f'{serializer_model._meta.app_label}.serializers.'
                    f'{serializer_model._base_model._meta.model_name}_'
                    f'{serializer_model._meta.model_name}'
                )

        # elif(
        #     serializer_name != 'ViewSerializer'
        #     and not serializer_model._is_submodel
        #     and self._context['view'].action in [ 'list', 'retrieve' ]
        # ):    # is a HTTP/GET request for model.

        #     print(f'SET: model module action = {self._context["view"].action}')

        #     # serializer_module = (
        #     #     f'{instance._meta.app_label}.serializers.'
        #     #     f'{instance._meta.model_name}'
        #     # )

        #     serializer_module = self.__module__


        # if (
        #     serializer_name != 'ViewSerializer'
        # ):    # Is a HTTP/GET Request

        #     print(f'SET: TicketCommentBase ViewSerializer action = {self._context["view"].action}')

        #     serializer_name = 'ViewSerializer'


        if serializer_module:    # Load and return the serialized data

            serializer_module = importlib.import_module(
                name = serializer_module
            )

            serializer = getattr(serializer_module, serializer_name, None)

            if serializer:

                return serializer(
                    serializer_model,
                    context = self.context
                ).data

        return super().to_representation(instance)



    def validate_triage(self, attrs):

        return attrs


    def validate_new_comment(self, attrs):

        # attrs['user'] = self.context['request'].user


        if 'ticket_id' in self.context['view'].kwargs:

            attrs['ticket_id'] = int(self.context['view'].kwargs['ticket_id'])


            if 'parent_id' in self.context['view'].kwargs:

                attrs['parent_id'] = int(self.context['view'].kwargs['parent_id'])

                attrs['parent'] = self.Meta.model()._base_model.objects.get( id = attrs['parent_id'] )


        else:

            raise centurion_exceptions.ValidationError(
                detail = {
                    'parent': 'Replying to a discussion reply is not possible'
                },
                code = 'single_discussion_replies_only'
            )

        return attrs



    def validate_update_comment(self, attrs):

        if self.instance.user != self.context['request'].user:    # Owner Edit

            if 'private' in attrs:

                if self.instance.private:

                    raise centurion_exceptions.ValidationError(
                        detail = {
                            'private': 'Once a comment is made private it can\'t be undone.'
                        },
                        code = 'owner_cant_remove_private'
                    )


        return attrs




    def validate(self, attrs):

        if self.context['view']._has_triage:

            attrs = self.validate_triage( attrs )


        if self.context['view'].action == 'create':

            attrs = self.validate_new_comment( attrs )

        elif self.context['view'].action in [ 'partial_update', 'update' ]:

            attrs = self.validate_update_comment( attrs )



        if attrs.get('parent', None):

            attrs['parent'].is_closed = bool( attrs.get('close_thread', False) )

            if not bool( attrs.get('close_thread', False) ):
                attrs['parent'].date_closed = None

            attrs['parent'].save()


        if attrs.get('close_thread', None) != None:

            del attrs['close_thread']


        attrs = super().validate( attrs = attrs )

        attrs['user'] = self.context['request'].user.get_entity()

        return attrs




    def is_valid(self, *, raise_exception=False):

        is_valid: bool = False

        is_valid = super().is_valid(raise_exception=raise_exception)

        return is_valid



@extend_schema_serializer(component_name = 'TicketCommentBaseViewSerializer')
class ViewSerializer(ModelSerializer):

    category = TicketCommentCategoryBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False )

    parent = BaseSerializer()

    template = BaseSerializer()

    ticket = TicketBaseBaseSerializer()

    user = EntityBaseSerializer()
