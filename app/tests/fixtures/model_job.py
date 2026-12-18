import pytest
# import random

# from datetime import datetime

from cohort.models import Job
# from itim.serializers.cluster import (
#     ClusterBaseSerializer,
#     ClusterModelSerializer,
#     ClusterViewSerializer
# )



@pytest.fixture( scope = 'class')
def model_job(clean_model_from_db):

    yield Job

    clean_model_from_db(Job)


@pytest.fixture( scope = 'class')
def kwargs_job(kwargs_centurionmodel, django_db_blocker,
    model_job,
    model_employee, kwargs_employee
):

    def factory():

        with django_db_blocker.unblock():

            user = model_employee.objects.create( **kwargs_employee() )

        kwargs = {
            **kwargs_centurionmodel(),

            'name': 'Random job name',
            'started': '2026-12-17T05:01:32.569652+00:00',
            'finished': '2026-12-17T05:04:32.605878+00:00',
            'status': model_job.StatusChoices.SUCCESS,
            'launched_by': user.user,
            'task': '',
            'unit_id': 'nodeidrandom',
        }

        return kwargs

    yield factory




# @pytest.fixture( scope = 'class')
# def serializer_job():

#     yield {
#         'base': ClusterBaseSerializer,
#         'model': ClusterModelSerializer,
#         'view': ClusterViewSerializer
#     }
