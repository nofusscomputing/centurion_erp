from django.core.exceptions import ValidationError
from django.db import models

from centurion_erp.access.models.entity import Entity

from centurion_erp.core.classes.icon import Icon
from centurion_erp.core.models.centurion import CenturionModel
from centurion_erp.core.models.ticket_base import TicketBase



class TicketDependency(
    CenturionModel
):

    _audit_enabled = False

    _notes_enabled = False

    _ticket_linkable = False

    save_model_history: bool = False

    class Meta:

        ordering = [
            'id'
        ]

        unique_together = [
            'ticket',
            'dependent_ticket'
        ]

        verbose_name = 'Ticket Dependency'

        verbose_name_plural = 'Ticket Dependencies'


    class Related(models.IntegerChoices):

        RELATED    = '1', 'Related'
        BLOCKS     = '2', 'Blocks'
        BLOCKED_BY = '3', 'Blocked By'


    model_notes = None


    ticket = models.ForeignKey(
        TicketBase,
        blank = False,
        help_text = 'This Ticket',
        null = False,
        on_delete = models.PROTECT,
        related_name = 'ticket',
        verbose_name = 'Ticket',
    )


    how_related = models.IntegerField(
        blank = False,
        choices = Related,
        help_text = 'How is the ticket related',
        verbose_name = 'How Related',
    )


    dependent_ticket = models.ForeignKey(
        TicketBase,
        blank = False,
        help_text = 'The Related Ticket',
        null = False,
        on_delete = models.PROTECT,
        related_name = 'dependent_ticket',
        verbose_name = 'Related Ticket',
    )

    user = models.ForeignKey(
        Entity,
        blank= False,
        help_text = 'Who added the dependency',
        on_delete = models.PROTECT,
        related_name = '+',
        verbose_name = 'User',
    )


    page_layout: dict = {
        "dataset": {
            "columns": [
                [
                    'how_related_icon',
                ],
                [
                    'display_name',
                ]
            ]
        },
        "table": [
            'id',
            'title',
            'status_badge',
            'opened_by',
            'organization',
            'created'
        ]
    }



    def __str__(self):

        if getattr(self, 'dependent_ticket', None):

            return str( '#' + str(self.dependent_ticket.id) )

        return ''


    @property
    def how_related_icon(self) -> list([Icon]):

        how_related = self.get_how_related_display()

        return [
            Icon(
                name = f'ticket_related_{str(how_related).lower()}',
                style = f"ticket-dependency-{str(how_related).lower().replace(' ' , '')}",
            )
        ]



    def clean_fields(self, exclude=None):

        self.organization = self.ticket.organization

        model = type(self)


        obj = model.objects.filter(
            models.Q(
                ticket = self.ticket,
                dependent_ticket = self.dependent_ticket
            )
        )


        exclude = {}
        if self.pk:

            obj = obj.exclude(
                pk = self.pk
            )



        if obj.count() > 0:

            raise ValidationError(
                message = {
                    'dependent_ticket': f"Ticket is already related to #{self.dependent_ticket.id}"
                },
                code = 'duplicate_entry'
            )

        if self.ticket == self.dependent_ticket:

            raise ValidationError(
                message = {
                    'dependent_ticket': "Ticket can not be assigned to itself as related"
                },
                code = 'self_not_related'
            )


        return super().clean_fields(exclude)



    def delete(self, using = None, keep_parents = None):

        super().delete(using = using, keep_parents = keep_parents)

        dependencies = self.__class__.objects.filter(    # Select the inverse dependency for removal
            ticket = self.dependent_ticket, dependent_ticket_id = self.ticket
        )

        for dependency in dependencies:
            dependency.delete()



    def get_url_kwargs(self, many = False) -> dict:

        kwargs = super().get_url_kwargs( many = many )

        kwargs['ticket_id'] = self.ticket.id

        return kwargs


    @property
    def parent_object(self):
        """ Fetch the parent object """

        return self.ticket
