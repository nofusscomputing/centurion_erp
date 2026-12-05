import pytest

from celery.contrib.testing.worker import start_worker

from django_celery_results.models import TaskResult

from centurion import celery_app
from centurion.tests.integration.test_integration_common import IntegrationCommon



@pytest.mark.task
class CenturionTaskTestCases(
    IntegrationCommon
):


    # @pytest.fixture
    # def celery_worker(self):

    #     celery_app.loader.import_default_modules()

    #     with start_worker(
    #         app = celery_app,
    #         concurrency = 1,
    #         pool = "solo",
    #         perform_ping_check = False,
    #         shutdown_timeout = 30,
    #     ) as worker:

    #         yield worker


    @pytest.mark.django_db(transaction=True)
    def test_send_task(self):
        """ Broker Integration Test

        Test to ensure that the broker can:

        - Receive a task
        - Work processes the task
        - results are saved to DB
        """

        result = celery_app.send_task(
            name = "centurion_erp.centurion.celery.DebugTask",
            kwargs = {
                "test": True,
                "type": 'integration',
            },
            ignore_result = False,
        )

        task_result = result.get(    # wait for the task to complete
            timeout=5,
            propagate=True,
        )

        task_record = TaskResult.objects.get(
            task_id=result.id
        )

        assert task_record.task_id == result.id, \
            'Test cant continue. Must be the actual task that was started'
        assert task_record.traceback is None, 'Test cant continue. Must have been no errors'

        assert task_record.status == "SUCCESS"



class CenturionTaskPyTest(
    CenturionTaskTestCases
):
    pass
