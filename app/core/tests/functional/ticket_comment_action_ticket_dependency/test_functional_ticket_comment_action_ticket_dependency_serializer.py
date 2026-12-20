import pytest

from centurion_erp.core.tests.functional.ticket_comment_action.test_functional_ticket_comment_action_serializer import (
    TicketCommentActionSerializerInheritedCases
)



@pytest.mark.model_ticketcommentactionticketdependency
class TicketCommentActionTicketDependencySerializerTestCases(
    TicketCommentActionSerializerInheritedCases
):
    pass


class TicketCommentActionTicketDependencySerializerInheritedCases(
    TicketCommentActionTicketDependencySerializerTestCases,
):
    pass


@pytest.mark.module_core
class TicketCommentActionTicketDependencySerializerPyTest(
    TicketCommentActionTicketDependencySerializerTestCases,
):
    pass
