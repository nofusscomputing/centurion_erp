from rest_framework import serializers

from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.devops.models.feature_flag import FeatureFlag



@extend_schema_serializer(component_name = 'PublicFeatureFlagViewSerializer')
class ViewSerializer(
    serializers.ModelSerializer,
):


    class Meta:

        model = FeatureFlag

        fields =  [
            'id',
            'name',
            'description',
            'enabled',
            'created',
            'modified',
        ]

        read_only_fields = [
            'id',
            'name',
            'description',
            'enabled',
            'created',
            'modified',
        ]


    def to_representation(self, instance):

        key_id = str(instance.created.year) + '-' + str(f'{instance.id:05}')

        return {
            key_id : {
                "name": instance.name,
                "description": instance.description,
                "enabled": instance.enabled,
                "created": instance.created,
                "modified": instance.modified
            }
        }
