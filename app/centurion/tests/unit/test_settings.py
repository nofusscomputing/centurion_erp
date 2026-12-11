import pytest

from django.conf import settings as django_settings
from django.shortcuts import reverse
from django.test import TestCase, Client

from kombu import Queue

from centurion import settings

from pytest_simplified.suites.attributes import ClassAttributesTestCases



class SettingsCeleryTestCases(
    ClassAttributesTestCases
):

    @pytest.fixture( scope = 'class')
    def test_class(self):
        return settings


    @property
    def parameterized_class_attributes(self):

        return {
            'CELERY_ACCEPT_CONTENT': {
                'type': list,
                'value': ['json']
            },
            'CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP': {
                'type': bool,
                'value': True
            },
            'CELERY_BROKER_URL': {
                'type': str,
                'value': 'amqp://admin:admin@127.0.0.1:5672/itsm'
            },
            'CELERY_BROKER_TRANSPORT_OPTIONS': {
                'type': dict,
                'value': {
                    "polling_interval": 1,
                }
            },
            'CELERY_BROKER_POOL_LIMIT': {
                'type': int,
                'value': 3
            },
            'CELERY_CACHE_BACKEND': {
                'type': str,
                'value': 'database'
            },
            'CELERY_DATABASE_CREATE_TABLES_AT_STARTUP': {
                'type': bool,
                'value': False
            },
            'CELERY_ENABLE_UTC': {
                'type': bool,
                'value': True
            },
            'CELERY_RESULT_BACKEND': {
                'type': str,
                'value': 'django-db'
            },
            'CELERY_RESULT_EXTENDED': {
                'type': bool,
                'value': True
            },
            'CELERY_TASK_SERIALIZER': {
                'type': str,
                'value': 'json'
            },
            'CELERY_TIMEZONE': {
                'type': str,
                'value': 'UTC'
            },
            'CELERY_TASK_CREATE_MISSING_QUEUES': {
                'type': bool,
                'value': True
            },
            'CELERY_TASK_DEFAULT_EXCHANGE': {
                'type': str,
                'value': 'CENTURION'
            },
            'CELERY_TASK_DEFAULT_PRIORITY': {
                'type': int,
                'value': 5
            },
            'CELERY_TASK_DEFAULT_QUEUE': {
                'type': str,
                'value': 'default'
            },
            'CELERY_TASK_QUEUES': {
                'type': tuple,
                'value': (
                    Queue( name = "default", exchange = 'CENTURION' ),
                )
            },
            'CELERY_TASK_SEND_SENT_EVENT': {
                'type': bool,
                'value': True
            },
            'CELERY_TASK_TIME_LIMIT': {
                'type': int,
                'value': 3600
            },
            'CELERY_TASK_TRACK_STARTED': {
                'type': bool,
                'value': True
            },
            'CELERY_WORKER_CONCURRENCY': {
                'type': int,
                'value': 2
            },
            'CELERY_WORKER_DEDUPLICATE_SUCCESSFUL_TASKS': {
                'type': bool,
                'value': True
            },
            'CELERY_WORKER_MAX_TASKS_PER_CHILD': {
                'type': int,
                'value': 1
            },
            'CELERY_WORKER_SEND_TASK_EVENTS': {
                'type': bool,
                'value': True
            },

        }



    def test_celery_cache_backend_exists(self, test_class):
        """ Check celery cache location exists
        val `CELERY_CACHE_BACKEND` is the name of the django cache to use.
        """

        assert test_class.CELERY_CACHE_BACKEND in test_class.CACHES



    def test_celery_results_app(self, test_class):
        """ Check celery results app"""

        assert 'django_celery_results' in test_class.INSTALLED_APPS



    def test_celery_timezone_matches_django(self, test_class):

        assert test_class.CELERY_TIMEZONE == test_class.TIME_ZONE



class SettingsDefaultTestCases(
    ClassAttributesTestCases
):

    @pytest.fixture( scope = 'class')
    def test_class(self):
        return settings


    @property
    def parameterized_class_attributes(self):

        return {
            'DEBUG': {
                'type': bool,
                'value': False
            },
            'LOGIN_REQUIRED': {
                'type': bool,
                'value': True
            },
            'METRICS_ENABLED': {
                'type': bool,
                'value': False
            },
            'USE_TZ': {
                'type': bool,
                'value': True
            },

        }


class SettingsPyTest(
    SettingsCeleryTestCases,
    SettingsDefaultTestCases
):
    pass



class SettingsValues(TestCase):
    """ Test Each setting that offers different functionality """


    @pytest.mark.skip( reason = 'to be re-written.' )
    def test_setting_value_login_required(self):
        """Some docstring defining what the test is checking."""
        client = Client()
        url = reverse('home')

        django_settings.LOGIN_REQUIRED = True

        response = client.get(url)

        assert response.status_code == 302 and response.url.startswith('/account/login')



    @pytest.mark.skip( reason = 'to be re-written.' )
    def test_setting_value_login_required_not(self):
        """Some docstring defining what the test is checking."""
        client = Client()
        url = reverse('home')
        
        django_settings.LOGIN_REQUIRED = False

        response = client.get(url)

        assert response.status_code == 200



    def test_setting_value_metrics_off_middleware(self):
        """ Metrics off check

        when metrics are off, its middleware must not exist in settings
        """

        assert (
            'django_prometheus.middleware.PrometheusBeforeMiddleware' not in settings.MIDDLEWARE
                and
            'django_prometheus.middleware.PrometheusAfterMiddleware' not in settings.MIDDLEWARE
            )



    def test_setting_value_metrics_off_installed_apps(self):
        """  Metrics off check

        when metrics are off, it should not be installed.
        """

        assert 'django_prometheus' not in settings.INSTALLED_APPS


    @pytest.mark.skip( reason = 'figure out how to test' )
    def test_setting_value_metrics_on_middleware(self):
        """ Metrics off check

        logic in settings adjusts middleware when `METRICS_ENABLED=True`

        when metrics are off, its middleware must not exist in settings
        """

        assert (
            'django_prometheus.middleware.PrometheusBeforeMiddleware' in settings.MIDDLEWARE
                and
            'django_prometheus.middleware.PrometheusAfterMiddleware' in settings.MIDDLEWARE
            )



    @pytest.mark.skip( reason = 'figure out how to test' )
    def test_setting_value_metrics_on_installed_apps(self):
        """  Metrics off check

        logic in settings adjusts installed apps when `METRICS_ENABLED=True`

        when metrics are off, it should not be installed.
        """

        settings.METRICS_ENABLED = True

        assert 'django_prometheus' in settings.INSTALLED_APPS
