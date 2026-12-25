from drf_spectacular.utils import extend_schema_serializer

from centurion_erp.access.models.contact import Contact

from centurion_erp.access.serializers.entity_person import (
    BaseSerializer as BaseBaseSerializer,
    ModelSerializer as BaseModelSerializer,
)
from centurion_erp.access.serializers.organization import TenantBaseSerializer



@extend_schema_serializer(component_name = 'ContactEntityBaseSerializer')
class BaseSerializer(
    BaseBaseSerializer,
):

    pass



@extend_schema_serializer(component_name = 'ContactEntityModelSerializer')
class ModelSerializer(
    BaseSerializer,
    BaseModelSerializer,
):
    """Contact Model

    This model first inherits from Person then inherits from the Entity Base model.
    """


    class Meta:

        model = Contact

        fields = [
            'id',
            'person_ptr_id',
            'organization',
            'display_name',
            'f_name',
            'm_name',
            'l_name',
            'dob',
            'email',
            'directory',
            'model_notes',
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



@extend_schema_serializer(component_name = 'ContactEntityViewSerializer')
class ViewSerializer(
    ModelSerializer,
    ):
    """Contact View Model

    This model inherits from the Person model.
    """

    organization = TenantBaseSerializer(many=False, read_only=True)
