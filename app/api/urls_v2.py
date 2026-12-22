from django.apps import apps
from django.urls import include, path

from centurion_erp.centurion_feature_flag.urls.django import (
    path,
)

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from centurion_erp.centurion_feature_flag.urls.routers import DefaultRouter

from centurion_erp.api.viewsets import (
    index as v2
)

from centurion_erp.centurion.viewsets.base import (
    index as base_index_v2,
    content_type as content_type_v2,
    group,
    permission,
    user
)

from centurion_erp.core.viewsets import (
    ticket,
    audit_history,
    centurion_model_notes,
    ticket_model_link,
)

app_name = "API"


router = DefaultRouter(trailing_slash=False)


history_type_names = ''
history_app_labels = ''
notes_type_names = ''
notes_app_labels = ''
ticket_model_links_app_labels = ''
ticket_model_links_type_names = ''
ticket_app_names = ''
ticket_type_names = ''

for model in apps.get_models():

    if getattr(model, '_audit_enabled', False):

        history_type_names += str(model().get_history_model_name()).lower()[:-12] + '|'

        if model._meta.app_label not in history_app_labels:

            history_app_labels += model._meta.app_label + '|'


    if getattr(model, '_notes_enabled', False):

        notes_type_names += str(f'{model._meta.object_name}').lower() + '|'

        if model._meta.app_label not in notes_app_labels:

            notes_app_labels += model._meta.app_label + '|'

    if getattr(model, '_ticket_linkable', False):

        ticket_model_links_type_names += str(f'{model._meta.object_name}').lower() + '|'

        if model._meta.app_label not in ticket_model_links_app_labels:

            ticket_model_links_app_labels += model._meta.app_label + '|'

    if issubclass(model, ticket.TicketBase):

        if(
            (not router._feature_flagging['2025-00009'] and 'change' in model._meta.model_name)
            or (not router._feature_flagging['2025-00010'] and 'incident' in model._meta.model_name)
            or (not router._feature_flagging['2025-00011'] and 'problem' in model._meta.model_name)
            or (not router._feature_flagging['2026-00012'] and 'request' in model._meta.model_name)
        ):
            continue


        ticket_app_names += model._meta.app_label + '|'
        ticket_type_names += model._meta.model_name + '|'


history_app_labels = str(history_app_labels)[:-1]
history_type_names = str(history_type_names)[:-1]

notes_app_labels = str(notes_app_labels)[:-1]
notes_type_names = str(notes_type_names)[:-1]

ticket_model_links_app_labels = str(ticket_model_links_app_labels)[:-1]
ticket_model_links_type_names = str(ticket_model_links_type_names)[:-1]

ticket_app_names = str(ticket_app_names)[:-1]
ticket_type_names = str(ticket_type_names)[:-1]


router.register('', v2.Index, basename='_api_v2_home')


router.register('/base', base_index_v2.Index, basename='_api_v2_base_home')
router.register('/base/content_type', content_type_v2.ViewSet, basename='_api_v2_content_type')
router.register('/base/group', group.ViewSet, basename='_api_group')
router.register('/base/permission', permission.ViewSet, basename='_api_permission')
router.register('/base/user', user.ViewSet, basename='_api_user')



router.register(
    prefix = (f'/(?P<app_label>({history_app_labels})+)/(?P<model_name>({history_type_names}'
        ')+)/(?P<model_id>[0-9]+)/history'),
    viewset = audit_history.ViewSet,
    basename = '_api_centurionaudit_sub'
)

router.register(
    prefix = (f'/(?P<app_label>({notes_app_labels})+)/(?P<model_name>({notes_type_names}'
        ')+)/(?P<model_id>[0-9]+)/notes'),
    viewset = centurion_model_notes.ViewSet,
    basename = '_api_centurionmodelnote_sub'
)

router.register(
    prefix = (f'/(?P<app_label>({ticket_model_links_app_labels}'
        f')+)/(?P<model_name>({ticket_model_links_type_names})+)/(?P<model_id>[0-9]+)/tickets'),
    viewset = ticket_model_link.ViewSet,
    basename = '_api_modelticket_sub'
)

router.register(
    prefix = (f'/(?P<app_label>({ticket_app_names}'
        f')+)/ticket/(?P<model_name>({ticket_type_names})+)'),
    viewset = ticket.ViewSet,
    basename = '_api_ticketbase_sub'
)


urlpatterns = [

    path('/schema', SpectacularAPIView.as_view(api_version='v2'), name='schema-v2',),
    path('/docs', SpectacularSwaggerView.as_view(url_name='schema-v2'), name='_api_v2_docs'),

]

urlpatterns += router.urls

urlpatterns += [
    path(route = "/access", view = include("centurion_erp.access.urls_api")),
    path(route = "/accounting", view = include("centurion_erp.accounting.urls")),
    path(route = "/assistance", view = include("centurion_erp.assistance.urls_api")),
    path(route = "/cohort", view = include("centurion_erp.cohort.urls_api"), feature_flag = '2026-00045'),
    path(route = "/config_management", view = include("centurion_erp.config_management.urls_api")),
    path(route = "/core", view = include("centurion_erp.core.urls_api")),
    path(route = "/devops", view = include("centurion_erp.devops.urls")),
    path(route = "/hr", view = include('centurion_erp.human_resources.urls')),
    path(route = "/itam", view = include("centurion_erp.itam.urls_api")),
    path(route = "/itim", view = include("centurion_erp.itim.urls_api")),
    path(route = "/project_management", view = include("centurion_erp.project_management.urls_api")),
    path(route = "/settings", view = include("centurion_erp.settings.urls_api")),
    path(route = '/public', view = include('centurion_erp.api.urls_public')),
]
