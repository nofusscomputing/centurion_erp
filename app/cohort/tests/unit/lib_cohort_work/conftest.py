import pytest

from centurion_erp.centurion.tasks import CenturionTask

from centurion_erp.cohort.lib.cohorts import CohortWork



@pytest.fixture( scope = 'class')
def test_class():
    yield CohortWork
