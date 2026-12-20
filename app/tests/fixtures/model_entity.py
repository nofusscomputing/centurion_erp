import pytest

from centurion_erp.access.models.entity import Entity
from centurion_erp.access.serializers.entity import (
    BaseSerializer,
    ModelSerializer,
    ViewSerializer
)



@pytest.fixture( scope = 'class')
def model_entity(clean_model_from_db):

    yield Entity

    # clean_model_from_db(Entity)


@pytest.fixture( scope = 'class')
def kwargs_entity( model_entity, kwargs_centurionmodel ):

    def factory():

        kwargs = {
            **kwargs_centurionmodel(),
        }

        return kwargs

    yield factory


@pytest.fixture( scope = 'class')
def serializer_entity():

    yield {
        'base': BaseSerializer,
        'model': ModelSerializer,
        'view': ViewSerializer
    }
