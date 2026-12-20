from centurion_erp.access.permissions.tenancy import TenancyPermissions

from centurion_erp.core.models.ticket_base import TicketBase



class TicketPermission(
    TenancyPermissions
):
    """Ticket Permissions

    After checking Tenancy permissions, check if the user has permissions:

    - `import`

    - `triage`

    and update the viewset with the results.

    Args:
        TenancyPermissions (Permission): Tenancy Based Permissions
    """

    def has_permission(self, request, view):
        has_permission = super().has_permission(request, view)

        tenancy = self.get_tenancy(view = view)

        model = view.model

        if(
            'ticket_id' in view.kwargs
            and not isinstance(model, TicketBase)
        ):
            model = TicketBase.objects.get(
                id = view.kwargs['ticket_id']
            ).get_related_model()

        if has_permission:

            if tenancy:

                view._has_import = request.user.has_perm(
                    permission = f'{model._meta.app_label}.import_{model._meta.model_name}',
                    tenancy = self.get_tenancy(view = view)
                )

                view._has_triage = request.user.has_perm(
                    permission = f'{model._meta.app_label}.triage_{model._meta.model_name}',
                    tenancy = self.get_tenancy(view = view)
                )

            elif view.action in [
                'list',    # Creating
                'metadata',
            ]:

                view._has_import = request.user.has_perm(
                    permission = f'{model._meta.app_label}.import_{model._meta.model_name}',
                    tenancy_permission = False
                )

                view._has_triage = request.user.has_perm(
                    permission = f'{model._meta.app_label}.triage_{model._meta.model_name}',
                    tenancy_permission = False
                )

        return has_permission