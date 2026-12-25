import pytest

from datetime import datetime

from centurion_erp.config_management.models.groups import ConfigGroups
from centurion_erp.config_management.serializers.config_group import  (
    ConfigGroupBaseSerializer,
    ConfigGroupModelSerializer,
    ConfigGroupViewSerializer,
)



@pytest.fixture( scope = 'class')
def model_configgroups(clean_model_from_db):

    yield ConfigGroups

    clean_model_from_db(ConfigGroups)


@pytest.fixture( scope = 'class')
def kwargs_configgroups(django_db_blocker,
    kwargs_centurionmodel
):

    def factory():

        kwargs = {
            **kwargs_centurionmodel(),
            'name': 'cg' + str( datetime.now().strftime("%H%M%S") + f"{datetime.now().microsecond // 100:04d}" ),
            'config': {"key": "one", "existing": "dont_over_write"},
            }

        return kwargs

    yield factory


@pytest.fixture( scope = 'class')
def serializer_configgroups():

    yield {
        'base': ConfigGroupBaseSerializer,
        'model': ConfigGroupModelSerializer,
        'view': ConfigGroupViewSerializer
    }
