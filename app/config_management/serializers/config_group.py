from rest_framework import serializers
from rest_framework.reverse import reverse

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.config_management.models.groups import ConfigGroups

from centurion_erp.itam.serializers.assetbase_itasset import (
    BaseSerializer as DeviceBaseSerializer
)



class ConfigGroupBaseSerializer(serializers.ModelSerializer):


    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.SerializerMethodField('get_url')

    def get_url(self, item) -> str:

        return item.get_url()


    class Meta:

        model = ConfigGroups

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



class ConfigGroupModelSerializer(
    common.CommonModelSerializer,
    ConfigGroupBaseSerializer
):


    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item )

        get_url.update({
            'child_groups': reverse(
                'v2:_api_configgroups_child-list',
                request = None,
                kwargs = {
                    'parent_group': item.pk
                }
            ),
            'configgroups': reverse(
                'v2:_api_configgroups-list',
                request = None,
            ),
            'group_software': reverse(
                'v2:_api_configgroupsoftware-list',
                request = None,
                kwargs = {
                    'config_group_id': item.pk
                }
            ),
            'organization': reverse(
                'v2:_api_tenant-list',
                request = None,
            ),
            'parent': reverse(
                'v2:_api_configgroups-list',
                request = None,
            ),
        })


        return get_url


    rendered_config = serializers.JSONField( source = 'render_config', read_only=True )


    child_count = serializers.CharField( source = 'count_children', read_only = True )


    class Meta:

        model = ConfigGroups

        fields = [
            'id',
            'display_name',
            'organization',
            'parent',
            'child_count',
            'name',
            'model_notes',
            'config',
            'hosts',
            'rendered_config',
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


    def get_field_names(self, declared_fields, info):

        fields = self.Meta.fields

        if 'view' in self._context:

            if 'parent_group' in self._context['view'].kwargs:

                self.Meta.read_only_fields += [
                    'organization',
                    'parent'
                ]

            else:

                if 'organization' in self.Meta.read_only_fields:
                    self.Meta.read_only_fields.remove('organization')


                if 'parent' in self.Meta.read_only_fields:
                    self.Meta.read_only_fields.remove('parent')


        return fields


    def is_valid(self, *, raise_exception=True) -> bool:

        is_valid = super().is_valid(raise_exception=raise_exception)

        if 'view' in self._context:

            if 'parent_group' in self._context['view'].kwargs:

                self.validated_data['parent_id'] = int(self._context['view'].kwargs['parent_group'])

                organization = self.Meta.model.objects.get(pk = int(self._context['view'].kwargs['parent_group']))

                self.validated_data['organization_id'] = organization.id

        return is_valid


    def validate(self, attrs):

        if self.instance:

            if hasattr(self.instance, 'parent_id') and 'parent' in self.initial_data:

                if self.initial_data['parent'] == self.instance.id:

                    raise serializers.ValidationError(
                        detail = {
                            'parent': 'Can not assign self as parent'
                        },
                        code = 'self_not_parent'
                    )

        attrs = super().validate( attrs = attrs )

        return attrs



class ConfigGroupViewSerializer(ConfigGroupModelSerializer):

    hosts = DeviceBaseSerializer(read_only = True, many = True)

    parent = ConfigGroupBaseSerializer( read_only = True )

    organization = TenantBaseSerializer( many=False, read_only=True )
