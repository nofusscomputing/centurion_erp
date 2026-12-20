from django.conf import settings
from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.db import models

from centurion_erp.access.fields import AutoLastModifiedField

from centurion_erp.core.models.centurion import CenturionModel
from centurion_erp.core.models.ticket.ticket_enum_values import TicketValues

from .project_states import ProjectState
from .project_types import ProjectType


class Project(
    CenturionModel
):

    _ticket_linkable = False

    model_tag = 'project'


    class Meta:

        ordering = [
            'code',
            'name',
        ]

        permissions = [
            ('import_project', 'Can import a project'),
        ]

        verbose_name = 'Project'

        verbose_name_plural = 'Projects'


    class Ticket_ExternalSystem(models.IntegerChoices): # <null|github|gitlab>
        GITHUB   = TicketValues.ExternalSystem._GITHUB_INT, \
            TicketValues.ExternalSystem._GITHUB_VALUE
        GITLAB   = TicketValues.ExternalSystem._GITLAB_INT, \
            TicketValues.ExternalSystem._GITLAB_VALUE

        CUSTOM_1 = TicketValues.ExternalSystem._CUSTOM_1_INT, \
            TicketValues.ExternalSystem._CUSTOM_1_VALUE
        CUSTOM_2 = TicketValues.ExternalSystem._CUSTOM_2_INT, \
            TicketValues.ExternalSystem._CUSTOM_2_VALUE
        CUSTOM_3 = TicketValues.ExternalSystem._CUSTOM_3_INT, \
            TicketValues.ExternalSystem._CUSTOM_3_VALUE
        CUSTOM_4 = TicketValues.ExternalSystem._CUSTOM_4_INT, \
            TicketValues.ExternalSystem._CUSTOM_4_VALUE
        CUSTOM_5 = TicketValues.ExternalSystem._CUSTOM_5_INT, \
            TicketValues.ExternalSystem._CUSTOM_5_VALUE
        CUSTOM_6 = TicketValues.ExternalSystem._CUSTOM_6_INT, \
            TicketValues.ExternalSystem._CUSTOM_6_VALUE
        CUSTOM_7 = TicketValues.ExternalSystem._CUSTOM_7_INT, \
            TicketValues.ExternalSystem._CUSTOM_7_VALUE
        CUSTOM_8 = TicketValues.ExternalSystem._CUSTOM_8_INT, \
            TicketValues.ExternalSystem._CUSTOM_8_VALUE
        CUSTOM_9 = TicketValues.ExternalSystem._CUSTOM_9_INT, \
            TicketValues.ExternalSystem._CUSTOM_9_VALUE



    class Priority(models.IntegerChoices):
        VERY_LOW  = TicketValues.Priority._VERY_LOW_INT, TicketValues.Priority._VERY_LOW_VALUE
        LOW       = TicketValues.Priority._LOW_INT, TicketValues.Priority._LOW_VALUE
        MEDIUM    = TicketValues.Priority._MEDIUM_INT, TicketValues.Priority._MEDIUM_VALUE
        HIGH      = TicketValues.Priority._HIGH_INT, TicketValues.Priority._HIGH_VALUE
        VERY_HIGH = TicketValues.Priority._VERY_HIGH_INT, TicketValues.Priority._VERY_HIGH_VALUE
        MAJOR     = TicketValues.Priority._MAJOR_INT, TicketValues.Priority._MAJOR_VALUE


    # class ProjectStates(enum):
    #     OPEN = 1
    #     CLOSED = 1

    external_ref = models.IntegerField(
        blank = True,
        help_text = 'External System reference',
        null = True,
        verbose_name = 'Reference Number',
    ) # external reference or null. i.e. github issue number


    external_system = models.IntegerField(
        blank = True,
        choices=Ticket_ExternalSystem,
        help_text = 'External system this item derives',
        null = True,
        verbose_name = 'External System',
    )

    parent = models.ForeignKey(
        to = 'self',
        blank = True,
        help_text = 'Parent project this project belongs to.',
        null = True,
        on_delete = models.PROTECT,
        related_name = 'children',
        verbose_name = 'Parent Project',
    )

    name = models.CharField(
        blank = False,
        help_text = 'Name of the item',
        max_length = 100,
        unique = True,
        verbose_name = 'Name'
    )


    description = models.TextField(
        blank = True,
        help_text = 'Outline of this Project',
        null = True,
        verbose_name = 'Description'
    )

    priority = models.IntegerField(
        blank = False,
        choices = Priority,
        default = Priority.LOW,
        help_text = 'Priority of the project',
        null = True,
        verbose_name ='Priority'
    )

    state = models.ForeignKey(
        ProjectState,
        blank = True,
        help_text = 'State of the project',
        on_delete = models.PROTECT,
        null = True,
        verbose_name = 'Project State'
    )


    project_type = models.ForeignKey(
        ProjectType,
        blank = True,
        help_text = 'Type of project',
        on_delete = models.PROTECT,
        null = True,
        verbose_name = 'Project Type'
    )

    code = models.CharField(
        blank = True,
        help_text = 'Project Code',
        max_length = 25,
        null = True,
        unique = True,
        verbose_name = 'Project Code',
    )

    planned_start_date = models.DateTimeField(
        blank = True,
        help_text = 'When the project is planned to have been started by.',
        null = True,
        verbose_name = 'Planned Start Date',
    )

    planned_finish_date = models.DateTimeField(
        blank = True,
        help_text = 'When the project is planned to be finished by.',
        null = True,
        verbose_name = 'Planned Finish Date',
    )

    real_start_date = models.DateTimeField(
        blank = True,
        help_text = 'When work commenced on the project.',
        null = True,
        verbose_name = 'Real Start Date',
    )

    real_finish_date = models.DateTimeField(
        blank = True,
        help_text = 'When work was completed for the project',
        null = True,
        verbose_name = 'Real Finish Date',
    )

    manager_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        blank = True,
        help_text = 'User who is the Project Manager',
        on_delete = models.PROTECT,
        null = True,
        related_name = 'manager_user',
        verbose_name = 'Manager'
    )

    manager_team =  models.ForeignKey(
        Group,
        blank = True,
        help_text = 'Group which contains the Project Managers',
        on_delete = models.PROTECT,
        null = True,
        verbose_name = 'Project Manager Group'
    )

    model_notes = None

    team_members = models.ManyToManyField(
        to = settings.AUTH_USER_MODEL,
        blank = True,
    )

    is_deleted = models.BooleanField(
        blank = False,
        default = False,
        help_text = 'Is this project considered deleted',
        null = False,
        verbose_name = 'Deleted',
    )

    modified = AutoLastModifiedField()



    def clean_fields(self, exclude=None):

        if self.parent is not None:

            if self.pk == self.parent.pk:

                raise ValidationError(
                    message = {'parent': 'Can not set self as parent'},
                    code = 'self_not_parent'
                )


        return super().clean_fields( exclude = exclude )



    page_layout: dict = {
        "dataset": {
            "columns": [
                [
                    'name',
                    'code',
                    'project_type',
                    'state',
                    'organization',
                    'modified'
                ]
            ]
        },
        "detail": [
            {
                "name": "Details",
                "slug": "details",
                "sections": [
                    {
                        "name": "Status",
                        "layout": "double",
                        "left": [
                            'state',
                            'duration_project',
                            'duration_children',
                        ],
                        "right": [
                            'completed',
                            'priority',
                            'estimation_project',
                            'estimation_children',
                        ]
                    },
                    {
                        "name": "Details",
                        "layout": "double",
                        "left": [
                            'organization',
                            'code',
                            'parent',
                            'name',
                            'project_type',
                        ],
                        "right": [
                            'planned_start_date',
                            'planned_finish_date',
                            'real_start_date',
                            'real_finish_date',
                            'created',
                            'modified',
                        ]
                    },
                    {
                        "layout": "double",
                        "left": [
                            'manager_user',
                        ],
                        "right": [
                            'manager_team',
                        ]
                    },
                    {
                        "layout": "single",
                        "fields": [
                            'description'
                        ]
                    }
                ]
            },
            {
                "name": "Sub Projects",
                "slug": "children",
                "sections": [
                    {
                        "layout": "table",
                        "field": "children",
                    }
                ]
            },
            {
                "name": "Tasks",
                "slug": "ticket",
                "sections": [
                    {
                        "sub_models": [
                            'changeticket',
                            'incidentticket',
                            'problemticket',
                            'projecttaskticket',
                            'requestticket',
                        ],
                        "layout": "table",
                        "field": "tickets",
                    }
                ]
            },
            {
                "name": "Milestones",
                "slug": "milestone",
                "sections": [
                    {
                        "layout": "table",
                        "field": "milestone",
                    }
                ]
            },
            {
                "name": "Knowledge Base",
                "slug": "kb_articles",
                "sections": [
                    {
                        "layout": "table",
                        "field": "knowledge_base",
                    }
                ]
            },
            {
                "name": "Notes",
                "slug": "notes",
                "sections": []
            },
        ],
        "table": [
            'code',
            'name',
            'project_type',
            'state',
            'organization',
            'modified'
        ]
    }


    fields_all: list = []

    fields_import: list = []



    def __str__(self):

        return self.name


    @property
    def duration_project(self) -> int:

        duration_project: int = 0

        from centurion_erp.core.models.ticket_base import TicketBase

        tickets = TicketBase.objects.filter(
            project = self.id
        )

        for ticket in tickets:

            duration_project = duration_project + int(ticket.ticket_duration)


        return int(duration_project)


    @property
    def duration_children(self) -> int:

        children = self.children.all()
        duration_children = self.duration_project

        for child_project in children:

            duration_children += child_project.duration_project


        if len(children) > 0:

            return int(duration_children)


        return None


    @property
    def estimation_project(self) -> int:

        estimation_project: int = 0

        from centurion_erp.core.models.ticket_base import TicketBase

        tickets = TicketBase.objects.filter(
            project = self.id
        )

        for ticket in tickets:

            estimation = ticket.ticket_estimation

            if ticket.ticket_estimation is None:

                estimation = 0


            estimation_project = estimation_project + int(estimation)


        return int(estimation_project)



    @property
    def estimation_children(self) -> int:

        children = self.children.all()
        estimation_children = self.estimation_project

        for child_project in children:

            estimation_children += child_project.estimation_project


        if len(children) > 0:

            return int(estimation_children)


        return None


    @property
    def percent_completed(self) -> str: # Auto-Calculate
        """ How much of the project is completed.

        Returns:
            str: Calculated percentage of project completion.
        """

        from centurion_erp.core.models.ticket_base import TicketBase

        ticket_status_closed = [
            TicketValues._CANCELLED_INT,
            TicketValues._CLOSED_INT,
            TicketValues._SOLVED_INT,
        ]

        all_tickets = TicketBase.objects.filter(
            project = self.id,
        )

        closed_tickets = TicketBase.objects.filter(
            project = self.id,
            status__in = ticket_status_closed
        )

        calculation: int = 0

        if len(all_tickets) > 0:

            if len(closed_tickets) > 0:

                calculation: int = int(
                    (
                        len(closed_tickets) / len(all_tickets)
                    ) * 100
                )

        return str(calculation) + '%'
