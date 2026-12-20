from django import dispatch
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

from rest_framework.reverse import reverse

from centurion_erp.access.models.tenancy import TenancyObject

from centurion_erp.assistance.models.knowledge_base import KnowledgeBase

from centurion_erp.centurion.lib.decorators import depreciate

from centurion_erp.core.lib.feature_not_used import FeatureNotUsed
from centurion_erp.core.middleware.get_request import get_request
from centurion_erp.core.models.ticket.ticket import Ticket

deleted_model = dispatch.Signal()



@depreciate(
    depreciated_in = '1.16.0',
    removed_in = '2.0',
    replacement = 'centurion_erp.core.models.models_ticket',
    skip_tests = True,
)
class TicketLinkedItem(TenancyObject):    # pragma: no cover

    class Meta:

        ordering = [
            'id'
        ]

        unique_together = (
            'ticket',
            'item_type',
            'item',
        )

        verbose_name = 'Ticket Linked Item'

        verbose_name_plural = 'Ticket linked Items'


    class Modules(models.IntegerChoices):
        CLUSTER                 = 1, 'Cluster'
        CONFIG_GROUP            = 2, 'Config Group'
        DEVICE                  = 3, 'Device'
        OPERATING_SYSTEM        = 4, 'Operating System'
        SERVICE                 = 5, 'Service'
        SOFTWARE                = 6, 'Software'

        KB                      = 7, 'Knowledge Base'
        TENANT                  = 8, 'Tenant'
        TEAM                    = 9, 'Team'
        FEATURE_FLAG            = 10, 'Feature Flag'
        SOFTWARE_VERSION        = 11, 'Software Version'
        TICKET_CATEGORY         = 12, 'Ticket Category'
        TICKET_COMMENT_CATEGORY = 13, 'Ticket Comment Category'
        PROJECT_STATE           = 14, 'Project State'
        GIT_REPOSITORY          = 15, 'Git Repository'
        ENTITY                  = 16, 'Entity'
        ROLE                    = 17, 'Role'
        ASSET                   = 18, 'Asset'
        IT_ASSET                = 19, 'IT Asset'


    is_global = None

    model_notes = None

    id = models.AutoField(
        blank=False,
        help_text = 'ID Number',
        primary_key=True,
        unique=True,
        verbose_name = 'Number',
    )

    ticket = models.ForeignKey(
        Ticket,
        blank= False,
        help_text = 'Ticket the item will be linked to',
        null = False,
        on_delete = models.CASCADE,
        verbose_name = 'Ticket',
    )

    item_type = models.IntegerField(
        blank= False,
        choices = Modules,
        help_text = 'Python Model location for linked item',
        null = False,
        verbose_name = 'Item Type',
    )

    item = models.IntegerField(
        blank = False,
        help_text = 'Item ID to link to ticket',
        null = False,
        verbose_name = 'Item ID',
    )

    table_fields: list = [
        'ticket',
        'status_badge',
        'created'
    ]


    def get_url( self, request = None ) -> str:

        if request:

            return reverse(
                "v2:_api_v2_ticket_linked_item-detail",
                request=request,
                kwargs={
                    'ticket_id': self.ticket.id,
                    'pk': self.id
                }
            )

        return reverse(
            "v2:_api_v2_ticket_linked_item-detail",
            kwargs={
                'ticket_id': self.ticket.id,
                'pk': self.id
            }
        )

    def get_url_kwargs_notes(self):

        return FeatureNotUsed


    def __str__(self) -> str:

        item_type: str = None

        if self.item_type == TicketLinkedItem.Modules.CLUSTER:

            item_type = 'cluster'

        elif self.item_type == TicketLinkedItem.Modules.CONFIG_GROUP:

            item_type = 'config_group'

        elif self.item_type == TicketLinkedItem.Modules.DEVICE:

            item_type = 'device'

        elif self.item_type == TicketLinkedItem.Modules.KB:

            item_type = 'knowledge_base'

        elif self.item_type == TicketLinkedItem.Modules.OPERATING_SYSTEM:

            item_type = 'operating_system'

        elif self.item_type == TicketLinkedItem.Modules.TENANT:

            item_type = 'tenant'

        elif self.item_type == TicketLinkedItem.Modules.SERVICE:

            item_type = 'service'

        elif self.item_type == TicketLinkedItem.Modules.SOFTWARE:

            item_type = 'software'

        elif self.item_type == TicketLinkedItem.Modules.TEAM:

            item_type = 'team'

        else:

            item_type = str(self.get_item_type_display()).lower().replace(' ', '_')


        if item_type:

            return f'${item_type}-{int(self.item)}'

        return str(self.item)


    @property
    def parent_object(self):
        """ Fetch the parent object """
        
        return self.ticket


    def save(self, force_insert=False, force_update=False, using=None, update_fields=None):

        super().save(force_insert=force_insert, force_update=force_update, using=using, update_fields=update_fields)

        request = get_request()

        if request:

            if request.user.pk:

                comment_user = request.user

            else:

                comment_user = None

        else:

            comment_user = None


        from centurion_erp.core.models.ticket.ticket_comment import TicketComment

        comment = TicketComment.objects.create(
            ticket = self.ticket,
            comment_type = TicketComment.CommentType.ACTION,
            body = f'linked {self}',
            source = TicketComment.CommentSource.DIRECT,
            user = comment_user,
        )

        comment.save()



@receiver(post_delete, sender=KnowledgeBase, dispatch_uid='knowledge_base_delete_signal')
def signal_deleted_model(sender, instance, using, **kwargs):    # pragma: no cover

    deleted_model.send(sender='knowledge_base_deleted', item_id=instance.id, item_type = TicketLinkedItem.Modules.KB)
