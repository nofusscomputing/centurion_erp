import pytest

from centurion_erp.itim.tests.unit.ticket_slm.test_unit_ticket_slm_serializer import (
    SLMTicketSerializerInheritedCases
)



@pytest.mark.model_requestticket
class RequestTicketSerializerTestCases(
    SLMTicketSerializerInheritedCases
):
    pass


class RequestTicketSerializerInheritedCases(
    RequestTicketSerializerTestCases
):
    pass



@pytest.mark.module_itim
class RequestTicketSerializerPyTest(
    RequestTicketSerializerTestCases
):
    pass