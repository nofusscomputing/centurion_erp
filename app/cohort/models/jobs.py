from django.conf import settings
from django.db import models

from centurion_erp.core.models.centurion import (
    CenturionModel
)


class Job(CenturionModel):
    """Cohort Jobs
    
    Tracking of Cohort jobs that have run
    """


    _audit_enabled = False

    _notes_enabled = False

    _ticket_linkable = False

    app_namespace = 'cohort'

    page_layout: dict = {
        "dataset":{
            "columns": [
                [
                    {
                        "field": "name",
                        "type": "link",
                        "key": "_self"
                    },
                    "id",
                ],
                [
                    'status',
                ]
            ]
        },
        "detail": [
            {
                "name": "Details",
                "slug": "details",
                "sections": [
                    {
                        "layout": "double",
                        "left": [
                            "id",
                            'name',
                            "launched_by",
                            "unit_id",
                        ],
                        "right": [
                            "organization",
                            "started",
                            "finished",
                        ]
                    },
                ]
            }
        ],
        "table": []
    }



    class StatusChoices(models.TextChoices):

        SCHEDULED = 'scheduled', 'Scheduled'
        SETUP = 'setup', 'Setup Job'
        SYNC = 'sync', 'Sync remote Cohort'
        PENDING = 'pending', 'Waiting to Start'

        STARTING = 'starting', 'Starting'
        RUNNING = 'running', 'Running'
        SUCCESS = 'successful', 'Successful'
        CANCELED = 'canceled', 'Canceled'
        ERROR = 'error', 'Error'
        FAILED = 'failed', 'Failed'



    class Meta:

        ordering = (
            'id',
        )

        verbose_name = 'Cohort Job'

        verbose_name_plural = 'Cohort Jobs'



    name = models.CharField(
        blank = False,
        help_text = 'The name of this playbook.',
        max_length = 50,
        verbose_name = 'Job Name',
    )

    started = models.DateTimeField(
        default = None,
        editable = False,
        help_text = 'When job started.',
        null = True,
        verbose_name = 'Started',
    )

    finished = models.DateTimeField(
        default = None,
        editable = False,
        help_text = 'When job finished.',
        null = True,
        verbose_name = 'Finished',
    )


    status = models.CharField(
        blank = False,
        default = StatusChoices.SCHEDULED,
        choices = StatusChoices,
        help_text = 'Current status of the job.',
        null = False,
        verbose_name = 'status',
        max_length = 30,
    )

    launched_by = models.ForeignKey(
        to = settings.AUTH_USER_MODEL,
        blank = False,
        help_text = 'User whom launched the job.',
        null = False,
        on_delete = models.PROTECT,
        verbose_name = 'Launched by'
    )

    task = models.ForeignKey(
        to = 'django_celery_results.TaskResult',
        blank = True,
        help_text = 'ID for the task.',
        null = True,
        on_delete = models.PROTECT,
        verbose_name = 'Task ID'
    )

    unit_id = models.CharField(
        blank = True,
        help_text = 'Cohort Work ID.',
        null = True,
        verbose_name = 'Work ID',
        max_length = 30,
    )

    # inventory    # Ansible inventory

    # project    # project found in

    # vars    # ansible variales

    # artifacts    # post run artifacts


    def __str__(self) -> str:

        return f'Job {self.id}'
