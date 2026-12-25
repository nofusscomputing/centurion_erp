from django.apps import AppConfig


class ItamConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'centurion_erp.itam'


    def ready(self):

        from centurion_erp.itam.signals import migration_device_models
