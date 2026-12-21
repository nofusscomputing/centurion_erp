import django

from django.contrib import admin
from django.contrib.auth.admin import (
    GroupAdmin as GroupAdminOriginal,
    UserAdmin as UserAdminOriginal
)

from django.contrib.auth.models import Group


from centurion_erp.access.models.tenant import Tenant
from centurion_erp.access.models.role import Role



class WebMasterPermissions:


    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser


    def has_add_permission(self, request, obj=None):
        return request.user.is_superuser


    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser


    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser



class ModelAdminBase(
    WebMasterPermissions,
    admin.ModelAdmin,
):
    pass



class TabularInlineBase(
    WebMasterPermissions,
    admin.TabularInline,
):

    pass



class RoleGroupsInline(
    TabularInlineBase,
):

    model = Role.groups.through

    extra = 0

    fields = [ 'group' ]

    fk_name = 'role'

    verbose_name = "Group"

    verbose_name_plural = "Groups"



@admin.register(Role)
class RoleAdmin(ModelAdminBase):

    fields = [ 'name', 'organization', 'created', 'modified' ]

    inlines = [ RoleGroupsInline ]

    readonly_fields = [ 'created', 'modified' ]



class TenantRoleInline(
    TabularInlineBase
):

    model = Role

    extra = 0

    fields = [ 'name' ]

    fk_name = 'organization'



@admin.register(Tenant)
class TenantAdmin(ModelAdminBase):

    fieldsets = [
        ( None, { "fields": [ "name", 'manager' ] } ),
    ]

    inlines = [ TenantRoleInline ]

    list_display = [ "name", "created", "modified" ]

    list_filter = [ "created" ]

    search_fields = [ "role" ]



class GroupRolesInline(
    TabularInlineBase
):

    model = Group.roles.through

    extra = 0

    fields = [ 'role' ]

    # fk_name = 'id'



admin.site.unregister(Group)



@admin.register(Group)
class GroupAdmin(
    GroupAdminOriginal,
    ModelAdminBase
):

    fields = [ 'name' ]

    inlines = [ GroupRolesInline ]

    readonly_fields = [ 'permissions' ]



class RoleUsersInline(
    TabularInlineBase
):

    model = Role.users.through

    fk_name = "centurionuser"

    extra = 0

    fields = [ 'centurionuser', 'role' ]

    verbose_name = "Role"

    verbose_name_plural = "Roles"



class UserAdmin(
    UserAdminOriginal,
    ModelAdminBase
):

    fieldsets = (
        ( None, { "fields": ( "username", "password" ) } ),
        ( "Personal info", { "fields": ( "first_name", "last_name", "email" ) } ),
        ( "Important dates", { "fields": ( "last_login", "date_joined" ) } ),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                ),
            },
        ),
    )

    inlines = [ RoleUsersInline ]

    readonly_fields = [ "last_login", "date_joined", 'user_permissions' ]



admin.site.register( django.contrib.auth.get_user_model(), UserAdmin )
