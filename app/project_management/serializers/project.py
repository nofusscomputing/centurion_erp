from rest_framework import serializers
from rest_framework.reverse import reverse

from centurion_erp.access.serializers.organization import TenantBaseSerializer

from centurion_erp.api.serializers import common
from centurion_erp.centurion.serializers.user import UserBaseSerializer

from centurion_erp.centurion.serializers.group import GroupBaseSerializer

from centurion_erp.core import fields as centurion_field

from centurion_erp.project_management.models.projects import Project
from centurion_erp.project_management.serializers.project_states import ProjectStateBaseSerializer
from centurion_erp.project_management.serializers.project_type import ProjectTypeBaseSerializer



class ProjectBaseSerializer(serializers.ModelSerializer):

    display_name = serializers.SerializerMethodField('get_display_name')

    def get_display_name(self, item) -> str:

        return str( item )

    url = serializers.HyperlinkedIdentityField(
        view_name="v2:_api_project-detail", format="html"
    )

    class Meta:

        model = Project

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



class ProjectModelSerializer(
    common.CommonModelSerializer,
    ProjectBaseSerializer,
):


    def get_url(self, item) -> dict:

        get_url = super().get_url( item = item )

        get_url.update({
            'milestone': reverse(
                viewname = "v2:_api_projectmilestone-list",
                request = None,
                kwargs={'project_id': item.pk}
            ),
            'tickets': reverse(
                viewname = "v2:_api_project_ticket_sub-list",
                request = None,
                kwargs={
                    'project_id': item.pk,
                    'model_name': 'ticketbase'
                }
            ),
            'children': f'{item.get_url( many = True)}?parent={item.pk}'
        })


        return get_url


    description = centurion_field.MarkdownField( required = False, style_class = 'large' )
    completed = serializers.CharField( source = 'percent_completed', read_only = True )

    class Meta:

        model = Project

        fields =  [
            'id',
            'external_ref',
            'external_system',
            'organization',
            'display_name',
            'parent',
            'name',
            'description',
            'priority',
            'state',
            'estimation_project',
            'duration_project',
            'duration_children',
            'estimation_children',
            'completed',
            'project_type',
            'code',
            'planned_start_date',
            'planned_finish_date',
            'real_start_date',
            'real_finish_date',
            'manager_user',
            'manager_team',
            'team_members',
            'is_deleted',
            'created',
            'modified',
            '_urls',
        ]

        read_only_fields = [
            'id',
            'estimation_project',
            'duration_project',
            'duration_children',
            'estimation_children',
            'completed',
            'display_name',
            'external_ref',
            'external_system',
            'created',
            'modified',
            '_urls',
        ]



class ProjectImportSerializer(ProjectModelSerializer):


    class Meta(ProjectModelSerializer.Meta):


        read_only_fields = [
            'id',
            'completed',
            'display_name',
            'created',
            'modified',
            '_urls',
        ]



class ProjectViewSerializer(ProjectModelSerializer):

    manager_team = GroupBaseSerializer( many = False, read_only = True )

    manager_user = UserBaseSerializer( many = False, read_only = True )

    organization = TenantBaseSerializer( many = False, read_only = True )

    parent = ProjectBaseSerializer( many = False, read_only = True )

    state = ProjectStateBaseSerializer( many = False, read_only = True )

    team_members = UserBaseSerializer( many = True, read_only = True )

    project_type = ProjectTypeBaseSerializer( many = False, read_only = True )
