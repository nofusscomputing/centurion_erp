import pytest
# import random

# from datetime import datetime

from cohort.models import Event
# from itim.serializers.cluster import (
#     ClusterBaseSerializer,
#     ClusterModelSerializer,
#     ClusterViewSerializer
# )



@pytest.fixture( scope = 'class')
def model_event(clean_model_from_db):

    yield Event

    clean_model_from_db(Event)


@pytest.fixture( scope = 'class')
def kwargs_event(kwargs_centurionmodel, django_db_blocker,
    model_itasset, kwargs_itasset,
    model_job, kwargs_job
):

    def factory():

        with django_db_blocker.unblock():

            host = model_itasset.objects.create( **kwargs_itasset() )

            job = model_job.objects.create( **kwargs_job() )

        kwargs = {
            **kwargs_centurionmodel(),

            'job': job,
            'host': host,
            'host_name': host.name,

            "uuid": "7c76b5f2-0848-4626-8524-f0efac9cdacf",
            "counter": 11,
            "stdout": "some randome text for standard out",
            "start_line": 8,
            "end_line": 11,
            "runner_ident": "Job 89",
            "event": "runner_on_ok",
            "pid": 54033,
            "created": "2026-12-17T05:01:32.606970+00:00",
            "parent_uuid": "f02f74a1-48a2-7907-e5c2-000000000005",
            "event_data": {
                "playbook": "testing.yaml",
                "playbook_uuid": "03e76c71-e830-49f9-8c03-d9f180feb50b",
                "play": "Cohort",
                "play_uuid": "f02f74a1-48a2-7907-e5c2-000000000003",
                "play_pattern": "all",
                "task": "Cohort Role",
                "task_uuid": "f02f74a1-48a2-7907-e5c2-000000000005",
                "task_action": "ansible.builtin.debug",
                "resolved_action": "ansible.builtin.debug",
                "task_args": "",
                "task_path": "/tmp/tmpbist8k78/project/testing.yaml:8",
                "host": "a-bb-ccc-dddd",
                "remote_addr": "a-bb-ccc-dddd",
                "res": {
                    "msg": "Hello from Receptor",
                    "_ansible_verbose_always": True,
                    "changed": False,
                    "_ansible_no_log": False
                },
                "start": "2026-12-17T05:01:32.569652+00:00",
                "end": "2026-12-17T05:01:32.605878+00:00",
                "duration": 0.036226,
                "event_loop": None,
                "uuid": "7c76b5f2-0848-4626-8524-f0efac9cdacf"
            },
        }

        return kwargs

    yield factory




# @pytest.fixture( scope = 'class')
# def serializer_cluster():

#     yield {
#         'base': ClusterBaseSerializer,
#         'model': ClusterModelSerializer,
#         'view': ClusterViewSerializer
#     }
