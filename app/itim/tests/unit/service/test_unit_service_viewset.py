
import pytest

from centurion_erp.api.tests.unit.viewset.test_unit_tenancy_viewset import ModelViewSetInheritedCases

from centurion_erp.itim.viewsets.service import (
    Service,
    ViewSet,
)



@pytest.mark.model_service
class ViewsetTestCases(
    ModelViewSetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet


    @property
    def parameterized_class_attributes(self):
        return {
            '_model_documentation': {
                'type': type(None),
            },
            'back_url': {
                'type': type(None),
            },
            'documentation': {
                'type': type(None),
                'value': None
            },
            'filterset_fields': {
                'value': [
                    'name',
                    'cluster',
                    'device',
                    'port'
                ]
            },
            'model': {
                'value': Service
            },
            'model_documentation': {
                'type': type(None),
            },
            'serializer_class': {
                'type': type(None),
            },
            'search_fields': {
                'value': [
                    'name'
                ]
            },
            'view_description': {
                'value': 'Physical Devices'
            },
            'view_name': {
                'type': type(None),
            },
            'view_serializer_name': {
                'type': type(None),
            }
        }



class ServiceViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_itim
class ServiceViewsetPyTest(
    ViewsetTestCases,
):

    pass
