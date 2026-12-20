from django.apps import AppConfig
from django.conf import settings
from kombu import Queue



class CohortConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "centurion_erp.cohort"



    def ready(self):

        settings.CELERY_TASK_QUEUES = settings.CELERY_TASK_QUEUES + (
            Queue( name = 'cohort', exchange = settings.CELERY_TASK_DEFAULT_EXCHANGE),
        )
