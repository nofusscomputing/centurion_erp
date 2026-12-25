import pytest

from django_celery_results.models import TaskResult

from centurion import celery_app
from centurion_erp.centurion.tests.integration.test_integration_common import IntegrationCommon



@pytest.mark.task
class CenturionTaskTestCases(
    IntegrationCommon
):

    def test_send_task(self, django_db_blocker):
        """ Broker Integration Test

        Test to ensure that the broker can:

        - Receive a task
        - Work processes the task
        - results are saved to DB
        """

        with django_db_blocker.unblock():

            result = celery_app.send_task(
                name = "centurion_erp.centurion.celery.DebugTask",
                kwargs = {
                    "test": True,
                    "type": 'integration',
                },
                ignore_result = False,
            )

            task_result = result.get(    # wait for the task to complete
                timeout=10,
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
