import pytest

from centurion_erp.api.tests.functional.viewset.test_functional_tenancy_viewset import ModelViewSetInheritedCases

from centurion_erp.project_management.viewsets.project import (
    ViewSet,
)



@pytest.mark.model_project
class ViewsetTestCases(
    ModelViewSetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet



class ProjectViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_project_management
class ProjectViewsetPyTest(
    ViewsetTestCases,
):

    pass
