import pytest

from centurion_erp.accounting.viewsets.asset import (
    NoDocsViewSet,
    ViewSet,
)

from centurion_erp.itam.tests.functional.itamasset_base.test_functional_itamasset_base_viewset import (
    ITAMAssetBaseViewsetInheritedCases
)



@pytest.mark.model_itasset
class ViewsetTestCases(
    ITAMAssetBaseViewsetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet



class ITAssetViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_itam
class ITAssetViewsetPyTest(
    ViewsetTestCases,
):

    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return NoDocsViewSet
