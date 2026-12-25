import pytest

from centurion_erp.centurion.tasks import CenturionTask

from centurion_erp.cohort.lib.cohorts import CohortRunner



@pytest.fixture( scope = 'class')
def test_class():
    yield CohortRunner
