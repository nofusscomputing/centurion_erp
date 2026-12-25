import pytest

from centurion_erp.api.tests.functional.viewset.test_functional_tenancy_viewset import ModelViewSetInheritedCases

from centurion_erp.devops.viewsets.feature_flag import (
    ViewSet,
)



@pytest.mark.model_featureflag
class ViewsetTestCases(
    ModelViewSetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet



class FeatureFlagViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_devops
class FeatureFlagViewsetPyTest(
    ViewsetTestCases,
):


    def test_function_get_meta_urls_self_url(self):
        pytest.xfail( reason = 'Base class does not require test' )

