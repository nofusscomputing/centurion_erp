import pytest

from centurion_erp.api.tests.functional.viewset.test_functional_tenancy_viewset import ModelViewSetInheritedCases

from centurion_erp.itim.viewsets.cluster import (
    ViewSet,
)



@pytest.mark.model_cluster
class ViewsetTestCases(
    ModelViewSetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet



class ClusterViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_itim
class ClusterViewsetPyTest(
    ViewsetTestCases,
):

    pass
