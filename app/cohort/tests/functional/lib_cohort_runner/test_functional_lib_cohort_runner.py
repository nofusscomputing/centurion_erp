import pytest

# from centurion_erp.cohort.tests.functional.lib_cohort_work.test_functional_lib_cohort_work import (
#     CohortWorkInheritedCases
# )



@pytest.mark.cohort
class CohortRunnerTestCases(
    # CohortWorkInheritedCases
):


    @pytest.fixture( scope = 'class')
    def test_class(self, test_class):
        return test_class



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function__callback_finished_callback_links_parent_uuid(self):
        """Check `_callback_finished_callback` function
        
        Ensure that for every entry, that the parent_uuid_pk is linked to actual model.
        """
        pass


class CohortRunnerInheritedCases(
    CohortRunnerTestCases,
):
    pass



@pytest.mark.module_cohort
class CohortRunnerPyTest(
    CohortRunnerTestCases
):
    pass