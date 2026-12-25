from django.core.exceptions import ValidationError
from django.db import models

from centurion_erp.core.models.centurion import (
    CenturionModel
)

from centurion_erp.itam.models.it_asset import ITAsset



class Event(CenturionModel):
    """Cohort Job Event
    
    When ever a cohort performs a runner task, it creates events.
    This model stores them.

    No field in this table is to be editable as its essentially a log of what
    has occurred.

    Fields for this model derive from an ansible-runner event. see
    https://docs.ansible.com/projects/runner/en/latest/intro/
    #runner-artifact-job-events-host-and-playbook-events Additionally from also
    running a runner task. The fields should only be those required to record
    the event and to correlate to an actual object, i.e. ITAsset, Service etc.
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
                        "field": "display_name",
                        "type": "link",
                        "key": "_self"
                    },
                    "id",
                    'parent',
                    "uuid",
                    "job",
                    "host",
                ],
                [
                    "organization",
                    "event_created",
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
                            'parent',
                            "uuid",
                            "job",
                            "host",
                        ],
                        "right": [
                            "organization",
                            "event_created",
                        ]
                    },
                ]
            }
        ],
        "table": []
    }


    class EventChoices(models.TextChoices):
        #
        # https://docs.ansible.com/projects/runner/en/latest/ansible_runner.display_callback/
        # Heading: #ansible_runner.display_callback.callback.awx_display.CallbackModule
        #

        PLAYBOOK_ON_PLAY_START = 'playbook_on_play_start', 'Play Started'

        PLAYBOOK_ON_START = 'playbook_on_start', 'Playbook Started'
        PLAYBOOK_ON_STATS = 'playbook_on_stats', 'Playbook Complete'

        PLAYBOOK_ON_TASK_START = 'playbook_on_task_start', 'Task Started'

        RUNNER_ON_ERROR = 'runner_on_error', 'Host Failure'
        RUNNER_ON_FAILED = 'runner_on_failed', 'Host Failed'
        RUNNER_ON_NO_HOSTS = 'runner_on_no_hosts', 'No Hosts Remaining'
        RUNNER_ON_OK = 'runner_on_ok', 'Host OK'
        RUNNER_ON_SKIPPED = 'runner_on_skipped', 'Host Skipped'
        RUNNER_ON_START = 'runner_on_start', 'Host Started'
        RUNNER_ON_UNREACHABLE = 'runner_on_unreachable', 'Host Unreachable'

        VERBOSE = 'verbose', 'Verbose'


    class Meta:

        ordering = (
            'event_created',
            'created',
        )

        verbose_name = 'Event'

        verbose_name_plural = 'Events'


    job = models.ForeignKey(
        to = 'cohort.Job',
        editable = False,
        null = False,
        on_delete = models.CASCADE,
        related_name = 'events',
    )

    host = models.ForeignKey(
        to = 'itam.ITAsset',
        default = None,
        editable = False,
        null = True,
        on_delete = models.CASCADE,
        related_name = '+',
    )

    host_name = models.CharField(
        default = '',
        editable = False,
        max_length = 100,
    )

    uuid = models.CharField(
        # default = None,
        editable = False,
        max_length = 100,
        # null = True
    )

    parent = models.ForeignKey(
        to = 'self',
        default = None,
        editable = False,
        null = True,
        on_delete = models.PROTECT,
        related_name = '+',
    )

    parent_uuid = models.CharField(
        default = None,
        editable = False,
        max_length = 100,
        null = True,
    )

    counter = models.PositiveIntegerField(
        default = 0,
        editable = False,
    )

    stdout = models.TextField(
        default = '',
        editable = False,
    )

    start_line = models.PositiveIntegerField(
        default = 0,
        editable = False,
    )

    end_line = models.PositiveIntegerField(
        default = 0,
        editable = False,
    )

    # runner_ident

    event = models.CharField(
        choices = EventChoices,
        max_length = 100,
    )


    # pid

    event_data = models.JSONField(
        blank = True,
        default = dict
    )

    event_created = models.DateTimeField(
        default = None,
        editable = False,
        null = True,
    )



    def clean_fields(self, exclude = None):

        self.organization = self.job.organization

        if not isinstance(self.event_data, dict):

            raise ValidationError(
                message = f'event_data must be of type dict and not {type(self.event_data)}.'
            )

        if self.host_name:

            host = ITAsset.objects.filter(name = self.host_name)

            if len(host) == 1:
                self.host = host.first()


        # if self.parent_uuid:
            #
            # disabled due to `save() prohibited to prevent data loss due to
            # unsaved related object 'parent'.`
            #

        #     parent = type(self).objects.get( uuid = self.parent_uuid )

        #     if parent:
        #         self.parent = parent


        return super().clean_fields(exclude)


    def __str__(self):

        return f'Job {self.job.id} event {self.id}'