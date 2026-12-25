import pytest

from centurion_erp.core.models.ticket_comment_action import TicketCommentAction
from centurion_erp.core.serializers.ticketcommentbase_ticketcommentaction import (
    BaseSerializer,
    ModelSerializer,
    ViewSerializer,
)



@pytest.fixture( scope = 'class')
def model_ticketcommentaction(clean_model_from_db):

    yield TicketCommentAction

    clean_model_from_db(TicketCommentAction)


@pytest.fixture( scope = 'class')
def kwargs_ticketcommentaction(
    model_ticketcommentaction, kwargs_ticketcommentbase,
):

    def factory():

        kwargs = {
            **kwargs_ticketcommentbase(),
        }

        return kwargs

    yield factory



@pytest.fixture( scope = 'class')
def serializer_ticketcommentaction():

    yield {
        'base': BaseSerializer,
        'model': ModelSerializer,
        'view': ViewSerializer
    }
