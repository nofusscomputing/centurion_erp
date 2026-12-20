import pytest

from centurion_erp.core.tests.functional.centurion_abstract.test_functional_centurion_abstract_model import (
    CenturionAbstractTenancyModelInheritedCases
)



@pytest.mark.model_configgroups
class ConfigGroupsModelTestCases(
    CenturionAbstractTenancyModelInheritedCases
):
    pass



class ConfigGroupsModelInheritedCases(
    ConfigGroupsModelTestCases,
):
    pass



@pytest.mark.module_config_management
class ConfigGroupsModelPyTest(
    ConfigGroupsModelTestCases,
):
    pass
