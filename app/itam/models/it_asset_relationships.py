from django.db import models
from django.db.models.base import ValidationError

from centurion_erp.core.mixins.centurion import Centurion


class ITAssetRelationships(Centurion):
    """IT Asset Children

    This model is a custom m2m table.
    
    It's used by `DeviceType` to denote what other devices can connect to it.
    Then when the user creates a device each of the relationships are added to
    the device as empty "slots."

    Then Device will use this for linking the children devices.

    Note:
    
    - when model is connected and parent = None. connection is to device model

    - when model is connected and parent != None connection is to device.
    """

    _audit_enabled = False

    _notes_enabled = False

    _ticket_linkable = False



    class Meta:

        ordering = [
            'child_asset_model__device_type__name',
            'child__name',
            'name',
        ]

        unique_together = [
            'parent',
            'child',
        ]

        verbose_name = 'Device Connection'

        verbose_name_plural = 'Device Connections'



    name = models.CharField(
        blank = False,
        help_text = 'Name used for templating the child assets name.',
        max_length = 100
    )

    asset_type = models.ForeignKey(
        to = 'itam.DeviceType',
        blank = True,
        help_text = 'Type of asset.',
        null = True,
        on_delete = models.PROTECT,
        related_name = '+',
        verbose_name = 'Type'
    )

    parent_asset_model = models.ForeignKey(
        to = 'itam.ITAssetModel',
        blank = False,
        help_text = 'Parent Asset Model.',
        on_delete = models.CASCADE,
        related_name = '+'
    )

    parent = models.ForeignKey(
        to = 'itam.ITAsset',
        blank = True,
        null = True,
        on_delete = models.CASCADE,
        related_name = '+'
    )

    child = models.ForeignKey(
        to = 'itam.ITAsset',
        blank = True,
        null = True,
        on_delete = models.CASCADE,
        related_name = 'parent_asset'
    )

    child_asset_model = models.ForeignKey(
        to = 'itam.ITAssetModel',
        blank = True,
        null = True,
        help_text = 'Child Asset model to limit this child to.',
        on_delete = models.CASCADE,
        related_name = '+'
    )

    page_layout: dict = {
        "detail": [
            {
                "name": "Details",
                "slug": "details",
                "sections": [
                    {
                        "layout": "double",
                        "left": [
                            'name',
                        ],
                        "right": [
                            "asset_type",
                        ]
                    },
                    {
                        "layout": "double",
                        'name': 'Child Model',
                        "left": [
                            'child_asset_model',
                        ],
                        "right": [
                            'child',
                        ]
                    },
                ]
            },
        ],
        "table": [
            'name',
            'parent_asset_model',
            'parent',
            'asset_type',
            'child_asset_model',
            'child',
        ]
    }



    def clean_fields(self, exclude=None):

        if self.child:


            if self.child_asset_model:

                if self.child.device_model != self.child_asset_model:

                    raise ValidationError(
                        message = {
                            'child': 'Child must be the same model as field `child_asset_model`.'
                        },
                        code = 'child_model_mismatch'
                    )

            if self.asset_type:

                if self.child.device_model.device_type != self.asset_type:

                    raise ValidationError(
                        message = {
                            'child': f'Child asset type ({self.child.device_model.device_type})' \
                                'does not match the required asset type {self.asset_type}' \
                                'for this connection.'
                        },
                        code = 'child_type_mismatch'
                    )

        return super().clean_fields(exclude)



    def get_url_kwargs(self, many=False) -> dict:
        kwargs = super().get_url_kwargs(many)

        kwargs['model_name'] = str( self.parent_asset_model._meta.model_name )
        kwargs['model_id'] = str( self.parent_asset_model.pk )

        if self.parent:
            kwargs['model_name'] = str( self.parent._meta.model_name )
            kwargs['model_id'] = str( self.parent.pk )


        kwargs['related_model_name'] = 'connections'


        return kwargs
