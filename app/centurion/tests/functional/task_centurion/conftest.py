import pytest

from centurion_erp.centurion.tasks import CenturionTask



@pytest.fixture( scope = 'class')
def test_class():
    yield CenturionTask
