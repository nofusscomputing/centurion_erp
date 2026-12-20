import pytest

from centurion_erp.centurion.tests.integration.test_integration_common import IntegrationCommon



@pytest.mark.task
class CeleryWorkerTestCases(
    IntegrationCommon
):

    def test_enpoint_metrics(self, auto_login_client):
        """ Test Endpoint

        Ensure that the metrics endpoint for the worker is functioning.
        Additionally, as file `app/centurion/celery.py` is not unit/function
        tested, This test ensures the worker starts (metrics work).
        """

        response = auto_login_client.request(
            auth = False,
            headers = {},
            method = "GET",
            url = 'http://127.0.0.1:8080',
        )

        assert response.status_code == 200


    def test_enpoint_metrics_has_metrics(self, auto_login_client):
        """ Test Endpoint

        Ensure that the metrics endpoint contains actual metrics.
        This test has choosen three random metrics to ensure the data exists.
        """

        response = auto_login_client.request(
            auth = False,
            headers = {},
            method = "GET",
            url = 'http://127.0.0.1:8080',
        )

        assert 'django_http_requests_latency_including_middlewares_seconds_bucket' \
            in str(response.content)

        assert 'django_http_exceptions_total_by_type_total' in str(response.content)

        assert 'django_model_inserts_total' in str(response.content)


class CeleryWorkerPyTest(
    CeleryWorkerTestCases
):
    pass
