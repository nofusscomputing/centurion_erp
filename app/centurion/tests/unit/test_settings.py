import pytest

from django.conf import settings as django_settings
from django.shortcuts import reverse
from django.test import TestCase, Client

from centurion import settings

from pytest_simplified.suites.attributes import ClassAttributesTestCases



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


    def test_setting_value_login_required(self):
        """Some docstring defining what the test is checking."""
        client = Client()
        url = reverse('home')

        django_settings.LOGIN_REQUIRED = True

        response = client.get(url)

        assert response.status_code == 302 and response.url.startswith('/account/login')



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
