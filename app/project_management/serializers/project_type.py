from rest_framework import serializers

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common

from centurion_erp.assistance.serializers.knowledge_base import KnowledgeBaseBaseSerializer

from centurion_erp.project_management.models.project_types import ProjectType



class ProjectTypeBaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_projecttype-detail", format="html"
    )


    class Meta:

        model = ProjectType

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


class ProjectTypeModelSerializer(
    common.CommonModelSerializer,
    ProjectTypeBaseSerializer
):


    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item )

        return get_url



    class Meta:

        model = ProjectType

        fields =  [
            'id',
            'organization',
            'display_name',
            'name',
            'model_notes',
            'runbook',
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



class ProjectTypeViewSerializer(ProjectTypeModelSerializer):

    organization = TenantBaseSerializer( many = False, read_only = True )

    runbook = KnowledgeBaseBaseSerializer( many = False, read_only = True )
