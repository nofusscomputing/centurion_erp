import pytest

from centurion_erp.itim.models.ticket_incident import IncidentTicket
from centurion_erp.itim.tests.unit.ticket_slm.test_unit_ticket_slm_viewset import (
    SLMTicketBaseViewsetInheritedCases
)



@pytest.mark.model_incidentticket
class IncidentTicketViewSetTestCases(
    SLMTicketBaseViewsetInheritedCases
):


    @property
    def parameterized_class_attributes(self):
        return {
            'model': {
                'value': IncidentTicket
            },
        }




class IncidentTicketViewSetInheritedCases(
    IncidentTicketViewSetTestCases
):
    pass



@pytest.mark.module_itim
class IncidentTicketViewSetPyTest(
    IncidentTicketViewSetTestCases
):
    pass