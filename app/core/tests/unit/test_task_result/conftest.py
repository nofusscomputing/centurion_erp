import pytest



@pytest.fixture( scope = 'class')
def model(request, model_taskresult):

    request.cls.model = model_taskresult

    yield request.cls.model

    del request.cls.model


@pytest.fixture( scope = 'class', autouse = True)
def model_kwargs(request, kwargs_taskresult):

    request.cls.kwargs_create_item = kwargs_taskresult()

    yield kwargs_taskresult


@pytest.fixture( scope = 'class')
def model_serializer(serializer_taskresult):

    yield serializer_taskresult

