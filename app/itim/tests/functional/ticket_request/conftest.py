import pytest

from centurion_erp.itim.models.request_ticket import RequestTicket



@pytest.fixture( scope = 'class')
def model(request):

    request.cls.model = RequestTicket

    yield request.cls.model

    del request.cls.model


@pytest.fixture
def create_serializer(serializer_requestticket):

    yield serializer_requestticket['model']


@pytest.fixture( scope = 'class', autouse = True)
def model_kwargs(request, kwargs_requestticket):

    request.cls.kwargs_create_item = kwargs_requestticket()

    yield kwargs_requestticket
