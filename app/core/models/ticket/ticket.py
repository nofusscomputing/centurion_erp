import difflib
import django

from django.conf import settings
from django.contrib.auth.models import Group
from django.db import models
from django.db.models import Q, signals, Sum
from django.forms import ValidationError

from rest_framework.reverse import reverse

from .ticket_enum_values import TicketValues

from centurion_erp.access.fields import AutoCreatedField, AutoLastModifiedField
from centurion_erp.access.models.tenancy import TenancyObject

from centurion_erp.centurion.lib.decorators import depreciate

from centurion_erp.core import exceptions as centurion_exceptions
from centurion_erp.core.lib.feature_not_used import FeatureNotUsed
from centurion_erp.core.lib.slash_commands import SlashCommands
from centurion_erp.core.middleware.get_request import get_request
from centurion_erp.core.models.ticket.ticket_category import TicketCategory

from centurion_erp.project_management.models.project_milestone import Project, ProjectMilestone



class TicketCommonFields(models.Model):    # pragma: no cover

    class Meta:
        abstract = True

    id = models.AutoField(
        blank=False,
        help_text = 'Ticket ID Number',
        primary_key=True,
        unique=True,
        verbose_name = 'Number',
    )

    created = AutoCreatedField(
        editable = True,
    )

    modified = AutoLastModifiedField()



@depreciate(
    depreciated_in = '1.16.0',
    removed_in = '2.0',
    replacement = 'centurion_erp.core.models.ticket_base',
    skip_tests = True,
)
class Ticket(
    SlashCommands,
    TenancyObject,
    TicketCommonFields,
):    # pragma: no cover

    save_model_history: bool = False


    class Meta:

        ordering = [
            'id'
        ]

        permissions = [
            ('add_ticket_request', 'Can add a request ticket'),
            ('change_ticket_request', 'Can change any request ticket'),
            ('delete_ticket_request', 'Can delete a request ticket'),
            ('import_ticket_request', 'Can import a request ticket'),
            ('purge_ticket_request', 'Can purge a request ticket'),
            ('triage_ticket_request', 'Can triage all request ticket'),
            ('view_ticket_request', 'Can view all request ticket'),

            ('add_ticket_incident', 'Can add a incident ticket'),
            ('change_ticket_incident', 'Can change any incident ticket'),
            ('delete_ticket_incident', 'Can delete a incident ticket'),
            ('import_ticket_incident', 'Can import a incident ticket'),
            ('purge_ticket_incident', 'Can purge a incident ticket'),
            ('triage_ticket_incident', 'Can triage all incident ticket'),
            ('view_ticket_incident', 'Can view all incident ticket'),

            ('add_ticket_problem', 'Can add a problem ticket'),
            ('change_ticket_problem', 'Can change any problem ticket'),
            ('delete_ticket_problem', 'Can delete a problem ticket'),
            ('import_ticket_problem', 'Can import a problem ticket'),
            ('purge_ticket_problem', 'Can purge a problem ticket'),
            ('triage_ticket_problem', 'Can triage all problem ticket'),
            ('view_ticket_problem', 'Can view all problem ticket'),

            ('add_ticket_change', 'Can add a change ticket'),
            ('change_ticket_change', 'Can change any change ticket'),
            ('delete_ticket_change', 'Can delete a change ticket'),
            ('import_ticket_change', 'Can import a change ticket'),
            ('purge_ticket_change', 'Can purge a change ticket'),
            ('triage_ticket_change', 'Can triage all change ticket'),
            ('view_ticket_change', 'Can view all change ticket'),

            ('add_ticket_project_task', 'Can add a project task'),
            ('change_ticket_project_task', 'Can change any project task'),
            ('delete_ticket_project_task', 'Can delete a project task'),
            ('import_ticket_project_task', 'Can import a project task'),
            ('purge_ticket_project_task', 'Can purge a project task'),
            ('triage_ticket_project_task', 'Can triage all project task'),
            ('view_ticket_project_task', 'Can view all project task'),
        ]

        unique_together = ('external_system', 'external_ref',)

        verbose_name = "Ticket"

        verbose_name_plural = "Tickets"



    class Ticket_ExternalSystem(models.IntegerChoices): # <null|github|gitlab>
        GITHUB   = TicketValues.ExternalSystem._GITHUB_INT, TicketValues.ExternalSystem._GITHUB_VALUE
        GITLAB   = TicketValues.ExternalSystem._GITLAB_INT, TicketValues.ExternalSystem._GITLAB_VALUE

        CUSTOM_1 = TicketValues.ExternalSystem._CUSTOM_1_INT, TicketValues.ExternalSystem._CUSTOM_1_VALUE
        CUSTOM_2 = TicketValues.ExternalSystem._CUSTOM_2_INT, TicketValues.ExternalSystem._CUSTOM_2_VALUE
        CUSTOM_3 = TicketValues.ExternalSystem._CUSTOM_3_INT, TicketValues.ExternalSystem._CUSTOM_3_VALUE
        CUSTOM_4 = TicketValues.ExternalSystem._CUSTOM_4_INT, TicketValues.ExternalSystem._CUSTOM_4_VALUE
        CUSTOM_5 = TicketValues.ExternalSystem._CUSTOM_5_INT, TicketValues.ExternalSystem._CUSTOM_5_VALUE
        CUSTOM_6 = TicketValues.ExternalSystem._CUSTOM_6_INT, TicketValues.ExternalSystem._CUSTOM_6_VALUE
        CUSTOM_7 = TicketValues.ExternalSystem._CUSTOM_7_INT, TicketValues.ExternalSystem._CUSTOM_7_VALUE
        CUSTOM_8 = TicketValues.ExternalSystem._CUSTOM_8_INT, TicketValues.ExternalSystem._CUSTOM_8_VALUE
        CUSTOM_9 = TicketValues.ExternalSystem._CUSTOM_9_INT, TicketValues.ExternalSystem._CUSTOM_9_VALUE



    class TicketStatus: # <draft|open|closed|in progress|assigned|solved|invalid>
        """ Ticket Status

        Status of the ticket. By design, not all statuses are available for ALL ticket types.

        ## Request / Incident ticket 

        - Draft
        - New
        - Assigned
        - Assigned (Planned)
        - Pending
        - Solved
        - Closed


        ## Problem Ticket

        - Draft
        - New
        - Accepted
        - Assigned
        - Assigned (Planned)
        - Pending
        - Solved
        - Under Observation
        - Closed

        ## Change Ticket

        - Draft
        - New
        - Evaluation
        - Approvals
        - Accepted
        - Pending
        - Testing
        - Qualification
        - Applied
        - Review
        - Closed
        - Cancelled
        - Refused

        """

        class All(models.IntegerChoices):

            DRAFT             = TicketValues._DRAFT_INT, TicketValues._DRAFT_STR
            NEW               = TicketValues._NEW_INT, TicketValues._NEW_STR
            ASSIGNED          = TicketValues._ASSIGNED_INT, TicketValues._ASSIGNED_STR
            ASSIGNED_PLANNING = TicketValues._ASSIGNED_PLANNING_INT, TicketValues._ASSIGNED_PLANNING_STR
            PENDING           = TicketValues._PENDING_INT, TicketValues._PENDING_STR
            SOLVED            = TicketValues._SOLVED_INT, TicketValues._SOLVED_STR
            CLOSED            = TicketValues._CLOSED_INT, TicketValues._CLOSED_STR
            INVALID           = TicketValues._INVALID_INT, TicketValues._INVALID_STR

            # Problem
            ACCEPTED          = TicketValues._ACCEPTED_INT, TicketValues._ACCEPTED_STR
            OBSERVATION       = TicketValues._OBSERVATION_INT, TicketValues._OBSERVATION_STR

            # change
            EVALUATION    = TicketValues._EVALUATION_INT, TicketValues._EVALUATION_STR
            APPROVALS     = TicketValues._APPROVALS_INT, TicketValues._APPROVALS_STR
            TESTING       = TicketValues._TESTING_INT, TicketValues._TESTING_STR
            QUALIFICATION = TicketValues._QUALIFICATION_INT, TicketValues._QUALIFICATION_STR
            APPLIED       = TicketValues._APPLIED_INT, TicketValues._APPLIED_STR
            REVIEW        = TicketValues._REVIEW_INT, TicketValues._REVIEW_STR
            CANCELLED     = TicketValues._CANCELLED_INT, TicketValues._CANCELLED_STR
            REFUSED       = TicketValues._REFUSED_INT, TicketValues._REFUSED_STR



        class Request(models.IntegerChoices):

            DRAFT             = TicketValues._DRAFT_INT, TicketValues._DRAFT_STR
            NEW               = TicketValues._NEW_INT, TicketValues._NEW_STR
            ASSIGNED          = TicketValues._ASSIGNED_INT, TicketValues._ASSIGNED_STR
            ASSIGNED_PLANNING = TicketValues._ASSIGNED_PLANNING_INT, TicketValues._ASSIGNED_PLANNING_STR
            PENDING           = TicketValues._PENDING_INT, TicketValues._PENDING_STR
            SOLVED            = TicketValues._SOLVED_INT, TicketValues._SOLVED_STR
            CLOSED            = TicketValues._CLOSED_INT, TicketValues._CLOSED_STR
            INVALID           = TicketValues._INVALID_INT, TicketValues._INVALID_STR



        class Incident(models.IntegerChoices):

            DRAFT             = TicketValues._DRAFT_INT, TicketValues._DRAFT_STR
            NEW               = TicketValues._NEW_INT, TicketValues._NEW_STR
            ASSIGNED          = TicketValues._ASSIGNED_INT, TicketValues._ASSIGNED_STR
            ASSIGNED_PLANNING = TicketValues._ASSIGNED_PLANNING_INT, TicketValues._ASSIGNED_PLANNING_STR
            PENDING           = TicketValues._PENDING_INT, TicketValues._PENDING_STR
            SOLVED            = TicketValues._SOLVED_INT, TicketValues._SOLVED_STR
            CLOSED            = TicketValues._CLOSED_INT, TicketValues._CLOSED_STR
            INVALID           = TicketValues._INVALID_INT, TicketValues._INVALID_STR



        class Problem(models.IntegerChoices):

            DRAFT             = TicketValues._DRAFT_INT, TicketValues._DRAFT_STR
            NEW               = TicketValues._NEW_INT, TicketValues._NEW_STR
            ACCEPTED          = TicketValues._ACCEPTED_INT, TicketValues._ACCEPTED_STR
            ASSIGNED          = TicketValues._ASSIGNED_INT, TicketValues._ASSIGNED_STR
            ASSIGNED_PLANNING = TicketValues._ASSIGNED_PLANNING_INT, TicketValues._ASSIGNED_PLANNING_STR
            PENDING           = TicketValues._PENDING_INT, TicketValues._PENDING_STR
            SOLVED            = TicketValues._SOLVED_INT, TicketValues._SOLVED_STR
            OBSERVATION       = TicketValues._OBSERVATION_INT, TicketValues._OBSERVATION_STR
            CLOSED            = TicketValues._CLOSED_INT, TicketValues._CLOSED_STR
            INVALID           = TicketValues._INVALID_INT, TicketValues._INVALID_STR



        class Change(models.IntegerChoices):
 
            DRAFT         = TicketValues._DRAFT_INT, TicketValues._DRAFT_STR
            NEW           = TicketValues._NEW_INT, TicketValues._NEW_STR
            EVALUATION    = TicketValues._EVALUATION_INT, TicketValues._EVALUATION_STR
            APPROVALS     = TicketValues._APPROVALS_INT, TicketValues._APPROVALS_STR
            ACCEPTED      = TicketValues._ACCEPTED_INT, TicketValues._ACCEPTED_STR
            PENDING       = TicketValues._PENDING_INT, TicketValues._PENDING_STR
            TESTING       = TicketValues._TESTING_INT, TicketValues._TESTING_STR
            QUALIFICATION = TicketValues._QUALIFICATION_INT, TicketValues._QUALIFICATION_STR
            APPLIED       = TicketValues._APPLIED_INT, TicketValues._APPLIED_STR
            REVIEW        = TicketValues._REVIEW_INT, TicketValues._REVIEW_STR
            CLOSED        = TicketValues._CLOSED_INT, TicketValues._CLOSED_STR
            CANCELLED     = TicketValues._CANCELLED_INT, TicketValues._CANCELLED_STR
            REFUSED       = TicketValues._REFUSED_INT, TicketValues._REFUSED_STR


        class Git(models.IntegerChoices):

            DRAFT             = TicketValues._DRAFT_INT, TicketValues._DRAFT_STR
            NEW               = TicketValues._NEW_INT, TicketValues._NEW_STR
            ASSIGNED          = TicketValues._ASSIGNED_INT, TicketValues._ASSIGNED_STR
            ASSIGNED_PLANNING = TicketValues._ASSIGNED_PLANNING_INT, TicketValues._ASSIGNED_PLANNING_STR
            CLOSED            = TicketValues._CLOSED_INT, TicketValues._CLOSED_STR
            INVALID           = TicketValues._INVALID_INT, TicketValues._INVALID_STR


        class ProjectTask(models.IntegerChoices):

            DRAFT             = TicketValues._DRAFT_INT, TicketValues._DRAFT_STR
            NEW               = TicketValues._NEW_INT, TicketValues._NEW_STR
            ASSIGNED          = TicketValues._ASSIGNED_INT, TicketValues._ASSIGNED_STR
            ASSIGNED_PLANNING = TicketValues._ASSIGNED_PLANNING_INT, TicketValues._ASSIGNED_PLANNING_STR
            PENDING           = TicketValues._PENDING_INT, TicketValues._PENDING_STR
            SOLVED            = TicketValues._SOLVED_INT, TicketValues._SOLVED_STR
            CLOSED            = TicketValues._CLOSED_INT, TicketValues._CLOSED_STR
            INVALID           = TicketValues._INVALID_INT, TicketValues._INVALID_STR




    class TicketType(models.IntegerChoices):
        """Centurion ERP has the following ticket types available:
        
        - Request

        - Incident

        - Change

        - Problem

        As we use a common model for **ALL** ticket types. Effort has been made to limit fields showing for a ticket type that it does not belong.
        If you find a field displayed that does not belong to a ticket, please create an [issue](https://github.com/nofusscomputing/centurion_erp).
        """

        REQUEST       = '1', 'Request'
        INCIDENT      = '2', 'Incident'
        CHANGE        = '3', 'Change'
        PROBLEM       = '4', 'Problem'
        ISSUE         = '5', 'Issue'
        MERGE_REQUEST = '6', 'Merge Request'
        PROJECT_TASK  = '7', 'Project Task'



    class TicketUrgency(models.IntegerChoices): # <null|github|gitlab>
        VERY_LOW  = '1', 'Very Low'
        LOW       = '2', 'Low'
        MEDIUM    = '3', 'Medium'
        HIGH      = '4', 'High'
        VERY_HIGH = '5', 'Very High'



    class TicketImpact(models.IntegerChoices):
        VERY_LOW  = '1', 'Very Low'
        LOW       = '2', 'Low'
        MEDIUM    = '3', 'Medium'
        HIGH      = '4', 'High'
        VERY_HIGH = '5', 'Very High'



    class TicketPriority(models.IntegerChoices):
        VERY_LOW  = TicketValues.Priority._VERY_LOW_INT, TicketValues.Priority._VERY_LOW_VALUE
        LOW       = TicketValues.Priority._LOW_INT, TicketValues.Priority._LOW_VALUE
        MEDIUM    = TicketValues.Priority._MEDIUM_INT, TicketValues.Priority._MEDIUM_VALUE
        HIGH      = TicketValues.Priority._HIGH_INT, TicketValues.Priority._HIGH_VALUE
        VERY_HIGH = TicketValues.Priority._VERY_HIGH_INT, TicketValues.Priority._VERY_HIGH_VALUE
        MAJOR     = TicketValues.Priority._MAJOR_INT, TicketValues.Priority._MAJOR_VALUE



    def validation_ticket_type(field):

        if not field:
            raise ValidationError('Ticket Type must be set')


    def validation_title(field):

        if not field:
            raise ValueError


    model_notes = None

    is_global = None


    status = models.IntegerField( # will require validation by ticket type as status for types will be different
        blank = False,
        choices=TicketStatus.All,
        default = TicketStatus.All.NEW,
        help_text = 'Status of ticket',
        # null=True,
        verbose_name = 'Status',
    )

    parent_ticket = models.ForeignKey(
        'self',
        blank = True,
        default = None,
        help_text = 'Parent of this ticket',
        null = True,
        on_delete = models.SET_NULL,
        verbose_name = 'Parent Ticket'
    )

    category = models.ForeignKey(
        TicketCategory,
        blank= True,
        help_text = 'Category for this ticket',
        null = True,
        on_delete = models.SET_NULL,
        verbose_name = 'Category',
    )

    title = models.CharField(
        blank = False,
        help_text = "Title of the Ticket",
        max_length = 100,
        unique = True,
        verbose_name = 'Title',
    )

    description = models.TextField(
        blank = False,
        help_text = 'Ticket Description',
        null = False,
        verbose_name = 'Description',
    ) # text, markdown


    urgency = models.IntegerField(
        blank = True,
        choices=TicketUrgency,
        default=TicketUrgency.VERY_LOW,
        help_text = 'How urgent is this tickets resolution for the user?',
        null=True,
        verbose_name = 'Urgency',
    ) 

    impact = models.IntegerField(
        blank = True,
        choices=TicketImpact,
        default=TicketImpact.VERY_LOW,
        help_text = 'End user assessed impact',
        null=True,
        verbose_name = 'Impact',
    ) 

    priority = models.IntegerField(
        blank = True,
        choices=TicketPriority,
        default=TicketPriority.VERY_LOW,
        help_text = 'What priority should this ticket for its completion',
        null=True,
        verbose_name = 'Priority',
    ) 


    external_ref = models.IntegerField(
        blank = True,
        default=None,
        help_text = 'External System reference',
        null=True,
        verbose_name = 'Reference Number',
    ) # external reference or null. i.e. github issue number


    external_system = models.IntegerField(
        blank = True,
        choices=Ticket_ExternalSystem,
        default=None,
        help_text = 'External system this item derives',
        null=True,
        verbose_name = 'External System',
    ) 


    ticket_type = models.IntegerField(
        blank = False,
        choices=TicketType,
        help_text = 'The type of ticket this is',
        validators = [ validation_ticket_type ],
        verbose_name = 'Type',
    ) 


    project = models.ForeignKey(
        Project,
        blank= True,
        help_text = 'Assign to a project',
        null = True,
        on_delete = models.SET_NULL,
        verbose_name = 'Project',
    )

    milestone = models.ForeignKey(
        ProjectMilestone,
        blank= True,
        help_text = 'Assign to a milestone',
        null = True,
        on_delete = models.SET_NULL,
        verbose_name = 'Project Milestone',
    )


    opened_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        blank= False,
        help_text = 'Who is the ticket for',
        null = False,
        on_delete = models.PROTECT,
        related_name = 'opened_by',
        verbose_name = 'Opened By',
    )


    subscribed_users = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank= True,
        help_text = 'Subscribe a User(s) to the ticket to receive updates',
        related_name = 'subscribed_users',
        symmetrical = False,
        verbose_name = 'Subscribed User(s)',
    )


    subscribed_teams = models.ManyToManyField(
        Group,
        blank= True,
        help_text = 'Subscribe a Group(s) to the ticket to receive updates',
        related_name = '+',
        symmetrical = False,
        verbose_name = 'Subscribed Group(s)',
    )

    assigned_users = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank= True,
        help_text = 'Assign the ticket to a User(s)',
        related_name = 'assigned_users',
        symmetrical = False,
        verbose_name = 'Assigned User(s)',
    )

    assigned_teams = models.ManyToManyField(
        Group,
        blank= True,
        help_text = 'Assign the ticket to a Group(s)',
        related_name = '+',
        symmetrical = False,
        verbose_name = 'Assigned Group(s)',
    )

    is_deleted = models.BooleanField(
        blank = False,
        default = False,
        help_text = 'Is the ticket deleted? And ready to be purged',
        null = False,
        verbose_name = 'Deleted',
    )

    date_closed = models.DateTimeField(
        blank = True,
        help_text = 'Date ticket closed',
        null = True,
        verbose_name = 'Closed Date',
    )

    planned_start_date = models.DateTimeField(
        blank = True,
        help_text = 'Planned start date.',
        null = True,
        verbose_name = 'Planned Start Date',
    )

    planned_finish_date = models.DateTimeField(
        blank = True,
        help_text = 'Planned finish date',
        null = True,
        verbose_name = 'Planned Finish Date',
    )

    estimate = models.IntegerField(
        blank = False,
        default = 0,
        help_text = 'Time Eastimated to complete this ticket in seconds',
        null = False,
        verbose_name = 'Estimation',
    )

    real_start_date = models.DateTimeField(
        blank = True,
        help_text = 'Real start date',
        null = True,
        verbose_name = 'Real Start Date',
    )

    real_finish_date = models.DateTimeField(
        blank = True,
        help_text = 'Real finish date',
        null = True,
        verbose_name = 'Real Finish Date',
    )


    # ?? date_edit date of last edit

    # this model uses a custom page layout
    page_layout: list = []

    table_fields: list = [
        'id',
        'title',
        'status_badge',
        'priority_badge',
        'impact_badge',
        'urgency_badge',
        'opened_by',
        'organization',
        'created'
    ]

    def __str__(self):

        return self.title

    common_fields: list(str()) = [
        'organization',
        'title',
        'description',
        'opened_by',
        'ticket_type',
        'assigned_users',
        'assigned_teams',
        'estimate',
    ]

    common_itsm_fields: list(str()) = common_fields + [
        'status',
        'category'
        'urgency',
        'project',
        'milestone',
        'priority',
        'impact',
        'subscribed_teams',
        'subscribed_users',

    ]

    fields_itsm_request: list(str()) = common_itsm_fields + [

    ]

    fields_itsm_incident: list(str()) = common_itsm_fields + [

    ]

    fields_itsm_problem: list(str()) = common_itsm_fields + [

    ]

    fields_itsm_change: list(str()) = common_itsm_fields + [
        
    ]


    common_git_fields: list(str()) = common_fields + [

    ]

    fields_git_issue: list(str()) = common_fields + [

    ]

    fields_git_merge_request: list(str()) = common_fields + [

    ]

    fields_project_task: list(str()) = common_fields + [
        'category',
        'milestone',
        'status',
        'urgency',
        'priority',
        'impact',
        'subscribed_teams',
        'subscribed_users',
        'planned_start_date',
        'planned_finish_date',
        'real_start_date',
        'real_finish_date',
    ]

    tech_fields = [
        'category',
        'project',
        'milestone',
        'assigned_users',
        'assigned_teams',
        'subscribed_teams',
        'subscribed_users',
        'status',
        'urgency',
        'impact',
        'priority',
        'planned_start_date',
        'planned_finish_date',
    ]


    @property
    def comments(self):

        if hasattr(self, '_ticket_comments'):

            return self._ticket_comments

        from centurion_erp.core.models.ticket.ticket_comment import TicketComment

        self._ticket_comments = TicketComment.objects.filter(
            ticket = self.id,
            parent = None,
        ).order_by('created')

        return self._ticket_comments


    @property
    def duration_ticket(self) -> str:

        comments = self.comments

        duration = comments.aggregate(Sum('duration'))['duration__sum']

        if not duration:

            duration = 0

        return str(duration)


    def get_url( self, request = None ) -> str:

        ticket_type = str(self.get_ticket_type_display()).lower().replace(' ', '_')

        kwargs = self.get_url_kwargs()

        if ticket_type == 'project_task':

            kwargs.update({
                'project_id': self.project.id
            })


        if request:

            return reverse(f"v2:_api_v2_ticket_{ticket_type}-detail", request=request, kwargs = kwargs )

        return reverse(f"v2:_api_v2_ticket_{ticket_type}-detail", kwargs = kwargs )


    def get_url_kwargs_notes(self):

        return FeatureNotUsed


    @property
    def linked_items(self) -> list(dict()):
        """Fetch items linked to ticket

        Returns:
            List of dict (list): List of dictionary with fields: id, name, type and url.
            Empty List (list): No items were found
        """

        linked_items: list = []

        if self.pk:

            from centurion_erp.core.models.ticket.ticket_linked_items import TicketLinkedItem

            items = TicketLinkedItem.objects.filter(
                ticket = self
            )

            if len(items) > 0:

                linked_items = items

        return linked_items


    def circular_dependency_check(self, ticket, parent, depth: int = 0) -> bool:
        """Confirm the parent ticket does not create circular dependencies

        A recursive check from `ticket` to `depth`. If a dependency is found.
        `False` will be returned

        Args:
            ticket (Ticket): The initial ticket to check against
            parent (Ticket): The parent ticket to check, 
            depth (int, optional): How deep the recursive check should go. Defaults to 0.

        Returns:
            True (bool): No circular dependency found
            False (bool): Circular dependency was found
        """

        depth = depth + 1
        depth_limit = 10

        results: bool = True

        if ticket == parent:

            results = False

        elif(
            self.parent_ticket
            and depth <= depth_limit
        ):

            results = self.circular_dependency_check(
                ticket = ticket,
                parent = self.parent_ticket,
                depth = depth
            )

        return results


    @property
    def related_tickets(self) -> list(dict()):

        related_tickets: list() = []

        query = RelatedTickets.objects.filter(
            Q(from_ticket_id=self.id)
                |
            Q(to_ticket_id=self.id)
        )

        for related_ticket in query:


            how_related:str = str(related_ticket.get_how_related_display()).lower()
            ticket_title: str = related_ticket.to_ticket_id.title

            project: int = 0

            if related_ticket.to_ticket_id_id == self.id:

                id = related_ticket.from_ticket_id.id


                if related_ticket.from_ticket_id.project:

                    project = related_ticket.from_ticket_id.project


                if related_ticket.from_ticket_id.status:

                    status:str = related_ticket.from_ticket_id.get_status_display()

                if str(related_ticket.get_how_related_display()).lower() == 'blocks':

                    how_related = 'blocked by'
                    ticket_title = related_ticket.from_ticket_id.title

                elif str(related_ticket.get_how_related_display()).lower() == 'blocked by':

                    how_related = 'blocks'


            elif related_ticket.from_ticket_id_id == self.id:

                id = related_ticket.to_ticket_id.id

                if related_ticket.to_ticket_id.project:

                    project = related_ticket.to_ticket_id.project

                if related_ticket.to_ticket_id.status:

                    status:str = related_ticket.to_ticket_id.get_status_display()


            related_tickets += [
                {
                    'id': id,
                    'type': related_ticket.to_ticket_id.get_ticket_type_display().lower().replace(' ', '_'),
                    'title': ticket_title,
                    'how_related': how_related.replace(' ', '_'),
                    'icon_filename': str('icons/ticket/ticket_' + how_related.replace(' ', '_') + '.svg'),
                    'project': project,
                    'status': str(status).lower(),
                    'markdown': str('#' + str(id))
                }
            ]

        return related_tickets


    def save(self, force_insert=False, force_update=False, using=None, update_fields=None):

        before = {}

        try:
            before = self.__class__.objects.get(pk=self.pk).__dict__.copy()
        except Exception:
            pass

        super().save(force_insert=force_insert, force_update=force_update, using=using, update_fields=update_fields)

        description = self.slash_command(self.description)

        if description != self.description:

            self.description = description

            self.save()

        after = self.__dict__.copy()

        changed_fields: list = []

        for field, value in before.items():

            if before[field] != after[field] and field != '_state':

                changed_fields = changed_fields + [ field ]

        request = get_request()

        from centurion_erp.core.models.ticket.ticket_comment import TicketComment

        for field in changed_fields:

            comment_field_value: str = None

            if field == 'category_id':

                value = 'None'

                if before[field]:

                    value = f"$ticket_category-{before[field]}"

                to_value = getattr(self.category, 'id', 'None')

                if to_value != 'None':

                    to_value = f"$ticket_category-{getattr(self.category, 'id', 'None')}"


                comment_field_value = f"changed category from {value} to {to_value}"

            elif field == 'impact':

                comment_field_value = f"changed {field} to {self.get_impact_display()}"

            elif field == 'urgency':

                comment_field_value = f"changed {field} to {self.get_urgency_display()}"

            elif field == 'priority':

                comment_field_value = f"changed {field} to {self.get_priority_display()}"


            elif field == 'organization':

                comment_field_value = f"Ticket moved from $organization-{before[field]} to $organization-{after[field]}"

            elif field == 'parent_ticket_id':

                value = 'None'

                if before[field]:

                    value = f"#{before[field]}"

                to_value = getattr(self.parent_ticket, 'id', 'None')

                if to_value != 'None':

                    to_value = f"#{getattr(self.parent_ticket, 'id', 'None')}"

                comment_field_value = f"Parent ticket changed from {value} to {to_value}"

            elif field == 'status':

                comment_field_value = f"changed {field} to {self.get_status_display()}"

            elif field == 'title':

                comment_field_value = f"Title changed ~~{before[field]}~~ to **{after[field]}**"

            elif field == 'project_id':

                value = 'None'

                if before[field]:

                    value = f"$project-{before[field]}"

                to_value = getattr(self.project, 'id', 'None')

                if to_value != 'None':

                    to_value = f"$project-{getattr(self.project, 'id', 'None')}"


                comment_field_value = f"changed project from {value} to {to_value}"

            elif field == 'milestone_id':

                value = 'None'

                if before[field]:

                    value = f"$milestone-{before[field]}"

                to_value = getattr(self.milestone, 'id', 'None')

                if to_value != 'None':

                    to_value = f"$milestone-{getattr(self.milestone, 'id', 'None')}"


                comment_field_value = f"changed milestone from {value} to {to_value}"

            elif field == 'planned_start_date':

                to_value = after[field]

                if to_value:

                    to_value = str(after[field].utcfromtimestamp(after[field].timestamp()))+ '+00:00'

                comment_field_value = f"changed Planned Start Date from _{before[field]}_ to **{to_value}**"

            elif field == 'planned_finish_date':

                to_value = after[field]

                if to_value:

                    to_value = str(after[field].utcfromtimestamp(after[field].timestamp()))+ '+00:00'

                comment_field_value = f"changed Planned Finish Date from _{before[field]}_ to **{to_value}**"

            elif field == 'real_start_date':

                to_value = after[field]

                if to_value:

                    to_value = str(after[field].utcfromtimestamp(after[field].timestamp()))+ '+00:00'

                comment_field_value = f"changed Real Start Date from _{before[field]}_ to **{to_value}**"

                to_value = after[field]

                if to_value:

                    to_value = str(after[field].utcfromtimestamp(after[field].timestamp()))+ '+00:00'

            elif field == 'real_finish_date':

                to_value = after[field]

                if to_value:

                    to_value = str(after[field].utcfromtimestamp(after[field].timestamp()))+ '+00:00'

                comment_field_value = f"changed Real Finish Date from _{before[field]}_ to **{to_value}**"


            elif field == 'description':

                comment_field_value = ''.join(
                    str(x) for x in list(
                        difflib.unified_diff(
                            str(before[field] + '\n').splitlines(keepends=True),
                            str(after[field] + '\n').splitlines(keepends=True),
                            fromfile = 'before',
                            tofile = 'after',
                            n = 10000,
                            lineterm = '\n'
                        )
                    )
                ) + ''

                comment_field_value = '<details><summary>Changed the Description</summary>\n\n``` diff \n\n' + comment_field_value + '\n\n```\n\n</details>'


            if (
                comment_field_value is None
                and field != 'created'
                and field != 'modified'
            ):

                raise centurion_exceptions.APIError(
                    detail = f'Action comment for field {field} will not be created. please report this as a bug.',
                    code = 'no_action_comment'
                )

            elif comment_field_value:

                if request:

                    if request.user.pk:

                        comment_user = request.user

                    else:

                        comment_user = None

                else:

                    comment_user = None

                comment = TicketComment.objects.create(
                    ticket = self,
                    comment_type = TicketComment.CommentType.ACTION,
                    body = comment_field_value,
                    source = TicketComment.CommentSource.DIRECT,
                    user = comment_user,
                )

                comment.save()

        signals.m2m_changed.connect(self.action_comment_ticket_users, Ticket.assigned_users.through)
        signals.m2m_changed.connect(self.action_comment_ticket_teams, Ticket.assigned_teams.through)

        signals.m2m_changed.connect(self.action_comment_ticket_users, Ticket.subscribed_users.through)
        signals.m2m_changed.connect(self.action_comment_ticket_teams, Ticket.subscribed_teams.through)



    @property
    def impact_badge(self):

        from centurion_erp.core.classes.badge import Badge

        text:str = '-'

        if self.impact:

            if self.impact == self.TicketImpact.VERY_LOW:

                text = 'Very Low'

            elif self.impact == self.TicketImpact.LOW:

                text = 'Low'

            elif self.impact == self.TicketImpact.MEDIUM:

                text = 'Medium'

            elif self.impact == self.TicketImpact.HIGH:

                text = 'High'

            elif self.impact == self.TicketImpact.VERY_HIGH:

                text = 'Very High'


        return Badge(
            icon_name = 'circle',
            icon_style = f"status {text.lower().replace(' ', '-')}",
            text = text,
            text_style = '',
        )


    @property
    def priority_badge(self):

        from centurion_erp.core.classes.badge import Badge

        text:str = '-'

        if self.priority:

            if self.priority == self.TicketPriority.VERY_LOW:

                text = 'Very Low'

            elif self.priority == self.TicketPriority.LOW:

                text = 'Low'

            elif self.priority == self.TicketPriority.MEDIUM:

                text = 'Medium'

            elif self.priority == self.TicketPriority.HIGH:

                text = 'High'

            elif self.priority == self.TicketPriority.VERY_HIGH:

                text = 'Very High'


        return Badge(
            icon_name = 'circle',
            icon_style = f"status {text.lower().replace(' ', '-')}",
            text = text,
            text_style = '',
        )


    @property
    def status_badge(self):

        from centurion_erp.core.classes.badge import Badge

        text:str = 'Add'

        if self.status:

            text:str = str(self.get_status_display())
            style:str = text.replace('(', '')
            style = style.replace(')', '')
            style = style.replace(' ', '_')

        return Badge(
            icon_name = f'ticket_status_{style.lower()}',
            icon_style = f'ticket-status-icon ticket-status-icon-{style.lower()}',
            text = text,
            text_style = f'ticket-status-text badge-text-ticket_status-{style.lower()}',
        )


    @property
    def urgency_badge(self):

        from centurion_erp.core.classes.badge import Badge

        text:str = '-'

        if self.urgency:

            if self.urgency == self.TicketUrgency.VERY_LOW:

                text = 'Very Low'

            elif self.urgency == self.TicketUrgency.LOW:

                text = 'Low'

            elif self.urgency == self.TicketUrgency.MEDIUM:

                text = 'Medium'

            elif self.urgency == self.TicketUrgency.HIGH:

                text = 'High'

            elif self.urgency == self.TicketUrgency.VERY_HIGH:

                text = 'Very High'


        return Badge(
            icon_name = 'circle',
            icon_style = f"status {text.lower().replace(' ', '-')}",
            text = text,
            text_style = '',
        )


    def ticketassigned(self, instance) -> bool:
        """ Check if the ticket has any assigned user(s)/team(s)"""

        users = len(instance.assigned_users.all())
        teams = len(instance.assigned_teams.all())

        if users < 1 and teams < 1:
            
            return False

        return True


    def assigned_status_update(self, instance) -> None:
        """Update Ticket status based off of assigned

        - If the ticket has any assigned team(s)/user(s), update the status to assigned.
        - If the ticket does not have any assigned team(s)/user(s), update the status to new.

        This method only updates the status if the existing status is New or Assigned.
        """

        assigned = self.ticketassigned(instance)

        if not assigned and instance.status == Ticket.TicketStatus.All.ASSIGNED:
            instance.status = Ticket.TicketStatus.All.NEW
            instance.save()

        elif assigned and instance.status == Ticket.TicketStatus.All.NEW:
            instance.status = Ticket.TicketStatus.All.ASSIGNED
            instance.save()


    def action_comment_ticket_users(self, sender, instance, action, reverse, model, pk_set, **kwargs):
        """ Ticket *_users many2many field

        - Create the action comment
        - Update ticket status to New/Assigned
        """

        pk: int = 0

        User = django.contrib.auth.get_user_model()

        user: list(User) = None
        comment_field_value: str = None

        if pk_set:

            pk = next(iter(pk_set))

            request = get_request()

            if pk:

                user = User.objects.get(pk = pk)

            if sender.__name__ == 'Ticket_assigned_users':

                if action == 'post_remove':

                    comment_field_value = f"Unassigned @" + str(user.username)

                elif action == 'post_add':

                    comment_field_value = f"Assigned @" + str(user.username)


                self.assigned_status_update(instance)


            elif sender.__name__ == 'Ticket_subscribed_users':

                if action == 'post_remove':

                    comment_field_value = f"Removed @{str(user.username)} as watching"

                elif action == 'post_add':

                    comment_field_value = f"Added @{str(user.username)} as watching"


            if comment_field_value:

                from centurion_erp.core.models.ticket.ticket_comment import TicketComment

                if request:

                    if request.user.pk:

                        comment_user = request.user

                    else:

                        comment_user = None

                else:

                    comment_user = None

                comment = TicketComment.objects.create(
                    ticket = instance,
                    comment_type = TicketComment.CommentType.ACTION,
                    body = comment_field_value,
                    source = TicketComment.CommentSource.DIRECT,
                    user = comment_user,
                )

                comment.save()



    def action_comment_ticket_teams(self, sender, instance, action, reverse, model, pk_set, **kwargs):
        """Ticket *_teams many2many field

        - Create the action comment
        - Update ticket status to New/Assigned
        """

        pk: int = 0

        team: list(Group) = None
        comment_field_value: str = None

        if pk_set:

            pk = next(iter(pk_set))

            request = get_request()

            if pk:

                team = Group.objects.get(pk = pk)

            if sender.__name__ == 'Ticket_assigned_teams':

                if action == 'post_remove':

                    comment_field_value = f"Unassigned team @" + str(team.team_name)

                elif action == 'post_add':

                    comment_field_value = f"Assigned team @" + str(team.team_name)


                self.assigned_status_update(instance)


            elif sender.__name__ == 'Ticket_subscribed_teams':

                if action == 'post_remove':

                    comment_field_value = f"Removed team @{str(team.team_name)} as watching"

                elif action == 'post_add':

                    comment_field_value = f"Added team @{str(team.team_name)} as watching"


            if comment_field_value:

                from centurion_erp.core.models.ticket.ticket_comment import TicketComment

                if request:

                    if request.user.pk:

                        comment_user = request.user

                    else:

                        comment_user = None

                else:

                    comment_user = None

                comment = TicketComment.objects.create(
                    ticket = instance,
                    comment_type = TicketComment.CommentType.ACTION,
                    body = comment_field_value,
                    source = TicketComment.CommentSource.DIRECT,
                    user = comment_user,
                )

                comment.save()



class RelatedTickets(TenancyObject):    # pragma: no cover

    class Meta:

        ordering = [
            'id'
        ]

        verbose_name = 'Related Ticket'

        verbose_name_plural = 'Related Tickets'


    class Related(models.IntegerChoices):
        RELATED = '1', 'Related'

        BLOCKS = '2', 'Blocks'

        BLOCKED_BY = '3', 'Blocked By'

    is_global = None

    model_notes = None

    id = models.AutoField(
        blank=False,
        help_text = 'Ticket ID Number',
        primary_key=True,
        unique=True,
        verbose_name = 'Number',
    )

    from_ticket_id = models.ForeignKey(
        Ticket,
        blank= False,
        help_text = 'This Ticket',
        null = False,
        on_delete = models.CASCADE,
        related_name = 'from_ticket_id',
        verbose_name = 'Ticket',
    )

    how_related = models.IntegerField(
        blank = False,
        choices = Related,
        help_text = 'How is the ticket related',
        verbose_name = 'How Related',
    )

    to_ticket_id = models.ForeignKey(
        Ticket,
        blank= False,
        help_text = 'The Related Ticket',
        null = False,
        on_delete = models.CASCADE,
        related_name = 'to_ticket_id',
        verbose_name = 'Related Ticket',
    )

    table_fields: list = [
        'id',
        'title',
        'status_badge',
        'opened_by',
        'organization',
        'created'
    ]


    def get_url( self, request = None ) -> str:

        if request:

            return reverse(
                "v2:_api_v2_ticket_related-detail",
                request = request,
                kwargs={
                    'ticket_id': self.from_ticket_id.id,
                    'pk': self.id
                }
            )

        return reverse(
                "v2:_api_v2_ticket_related-detail",
                kwargs={
                    'ticket_id': self.from_ticket_id.id,
                    'pk': self.id
                }
            )


    def get_url_kwargs_notes(self):

        return FeatureNotUsed



    @property
    def parent_object(self):
        """ Fetch the parent object """
        
        return self.from_ticket_id


    def save(self, force_insert=False, force_update=False, using=None, update_fields=None):

        super().save(force_insert=force_insert, force_update=force_update, using=using, update_fields=update_fields)

        if self.how_related == self.Related.BLOCKED_BY:

            comment_field_value_from = f"added #{self.from_ticket_id.id} as blocked by #{self.to_ticket_id.id}"
            comment_field_value_to = f"added #{self.to_ticket_id.id} as blocking #{self.from_ticket_id.id}"

        elif self.how_related == self.Related.BLOCKS:

            comment_field_value_from = f"added #{self.from_ticket_id.id} as blocking #{self.to_ticket_id.id}"
            comment_field_value_to = f"added #{self.to_ticket_id.id} as blocked by #{self.from_ticket_id.id}"

        elif self.how_related == self.Related.RELATED:

            comment_field_value_from = f"added #{self.from_ticket_id.id} as related to #{self.to_ticket_id.id}"
            comment_field_value_to = f"added #{self.to_ticket_id.id} as related to #{self.from_ticket_id.id}"


        request = get_request()


        if request:

            if request.user.pk:

                comment_user = request.user

            else:

                comment_user = None

        else:

            comment_user = None


        from centurion_erp.core.models.ticket.ticket_comment import TicketComment

        if comment_field_value_from:

            comment = TicketComment.objects.create(
                ticket = self.from_ticket_id,
                comment_type = TicketComment.CommentType.ACTION,
                body = comment_field_value_from,
                source = TicketComment.CommentSource.DIRECT,
                user = comment_user,
            )

            comment.save()


        if comment_field_value_to:

            comment = TicketComment.objects.create(
                ticket = self.to_ticket_id,
                comment_type = TicketComment.CommentType.ACTION,
                body = comment_field_value_to,
                source = TicketComment.CommentSource.DIRECT,
                user = comment_user,
            )

            comment.save()

    def __str__(self):

        return str( '#' + str(self.from_ticket_id.id) )
