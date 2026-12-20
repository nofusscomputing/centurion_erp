import pytest

from datetime import datetime

from centurion_erp.config_management.models.groups import ConfigGroupSoftware
from centurion_erp.config_management.serializers.config_group_software import (
    ConfigGroupBaseSerializer,
    ConfigGroupSoftwareModelSerializer,
    ConfigGroupSoftwareViewSerializer
)



@pytest.fixture( scope = 'class')
def model_configgroupsoftware(clean_model_from_db):

    yield ConfigGroupSoftware

    clean_model_from_db(ConfigGroupSoftware)


@pytest.fixture( scope = 'class')
def kwargs_configgroupsoftware(django_db_blocker,
    kwargs_software, model_software,
    kwargs_centurionmodel, model_configgroups, kwargs_configgroups,
    model_itassetsoftware
):


    def factory():

        with django_db_blocker.unblock():

            centurion_kwargs = kwargs_centurionmodel()

            random_str = str( datetime.now().strftime("%H%M%S") + f"{datetime.now().microsecond // 100:04d}" )

            software_kwargs = kwargs_software()
            software_kwargs.update({
                'name': 'cgs' + str(random_str),
                'organization': centurion_kwargs['organization']
            })

            software = model_software.objects.create( **software_kwargs )


            group_kwargs = kwargs_configgroups()
            group_kwargs.update({
                'name': 'cgg' + random_str,
                'organization': centurion_kwargs['organization']
            })

            group = model_configgroups.objects.create( **group_kwargs )

            kwargs = {
                **centurion_kwargs,
                'software': software,
                'config_group': group,
                'action': model_itassetsoftware.Actions.INSTALL,
                }

        return kwargs

    yield factory


@pytest.fixture( scope = 'class')
def serializer_configgroupsoftware():

    yield {
        'base': ConfigGroupBaseSerializer,
        'model': ConfigGroupSoftwareModelSerializer,
        'view': ConfigGroupSoftwareViewSerializer
    }
