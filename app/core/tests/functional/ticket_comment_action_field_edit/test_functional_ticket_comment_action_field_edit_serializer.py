import pytest

from centurion_erp.core.tests.functional.ticket_comment_action.test_functional_ticket_comment_action_serializer import (
    TicketCommentActionSerializerInheritedCases
)



@pytest.mark.model_ticketcommentactionfieldedit
class TicketCommentActionFieldEditSerializerTestCases(
    TicketCommentActionSerializerInheritedCases
):
    pass


class TicketCommentActionFieldEditSerializerInheritedCases(
    TicketCommentActionFieldEditSerializerTestCases,
):
    pass


@pytest.mark.module_core
class TicketCommentActionFieldEditSerializerPyTest(
    TicketCommentActionFieldEditSerializerTestCases,
):
    pass
