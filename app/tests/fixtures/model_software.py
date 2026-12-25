import pytest
import random

from centurion_erp.itam.models import Software
from centurion_erp.itam.serializers.software import (
    BaseSerializer,
    ModelSerializer,
    ViewSerializer,
)



@pytest.fixture( scope = 'class')
def model_software(clean_model_from_db):

    yield Software

    # clean_model_from_db(Software)


@pytest.fixture( scope = 'class')
def kwargs_software(kwargs_centurionmodel, django_db_blocker,
    model_company, kwargs_company,
    model_softwarecategory, kwargs_softwarecategory
):

    def factory():

        with django_db_blocker.unblock():

            publisher = model_company.objects.create( **kwargs_company() )

            kwargs = kwargs_softwarecategory()
            kwargs['name'] = 'soft_c_' + str( random.randint(1,999) ) + str( random.randint(1,999) ) + str( random.randint(1,999) ),

            category = model_softwarecategory.objects.create( **kwargs )

        kwargs = {
            **kwargs_centurionmodel(),
            'publisher': publisher,
            'name': 'software_' + str( random.randint(1,999) ) + str( random.randint(1,999) ) + str( random.randint(1,999) ),
            'category': category,
        }

        return kwargs

    yield factory


@pytest.fixture( scope = 'class')
def serializer_software():

    yield {
        'base': BaseSerializer,
        'model': ModelSerializer,
        'view': ViewSerializer
    }
