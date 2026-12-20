from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'centurion_erp.core'

    def ready(self):

        import centurion_erp.core.models.meta

        from centurion_erp.core.signal import (
            audit_history,
            migration_remove_permissions,
            ticket_action_comment,
            ticket_action_comment_model_link,
            ticket_action_comment_ticket_dependency,
        )
        from centurion_erp.core.signal.ticketbase_validation_m2m_assigned_to import (
            ticketbase_validation_m2m_assigned_to
        )

        from django.conf import settings
        from centurion import celery_app

        celery_app.autodiscover_tasks(
            packages = [
                AppConfig.create(app).name
                for app in settings.INSTALLED_APPS
            ],
            force=True
        )
