import pytest

from datetime import datetime

from django_celery_results.models import TaskResult

from centurion_erp.core.serializers.celery_log import (
    TaskResultBaseSerializer as BaseSerializer,
    TaskResultModelSerializer as ModelSerializer,
    TaskResultViewSerializer as ViewSerializer
)



@pytest.fixture( scope = 'class')
def model_taskresult(clean_model_from_db):

    yield TaskResult

    clean_model_from_db(TaskResult)


@pytest.fixture( scope = 'class')
def kwargs_taskresult():


    def factory():

        kwargs = {
            'task_id': str( datetime.now().strftime("%H%M%S"
                ) + f"{datetime.now().microsecond // 100:04d}" ),
            'task_name': 'itam.tasks.process_inventory',
            'task_args': '{"random": "value"}',
            'task_kwargs': 'sdas',
            'status': "SUCCESS",
            'worker': "debug-itsm@laptop2",
            'content_type': "application/json",
            'content_encoding': "utf-8",
            'result': "finished...",
            'traceback': "a trace",
            'meta': 'meta',
            'periodic_task_name': 'a name' + \
                str( datetime.now().strftime("%H%M%S") + f"{datetime.now().microsecond // 100:04d}" ),

        }

        return kwargs

    yield factory



@pytest.fixture( scope = 'class')
def serializer_taskresult():

    yield {
        'base': BaseSerializer,
        'model': ModelSerializer,
        'view': ViewSerializer
    }
