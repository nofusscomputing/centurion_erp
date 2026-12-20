import pytest

from centurion_erp.api.tests.unit.viewset.test_unit_tenancy_viewset import ModelViewSetInheritedCases

from centurion_erp.itam.viewsets.operating_system import (
    OperatingSystem,
    ViewSet,
)



@pytest.mark.model_operatingsystem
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
            },
            'filterset_fields': {
                'value': [
                    'organization',
                    'publisher',
                    'operatingsystemversion',
                ]
            },
            'model': {
                'value': OperatingSystem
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
                'value': 'Operating Systems'
            },
            'view_name': {
                'type': type(None),
            },
            'view_serializer_name': {
                'type': type(None),
            }
        }



class OperatingSystemViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_itam
class OperatingSystemViewsetPyTest(
    ViewsetTestCases,
):

    pass
