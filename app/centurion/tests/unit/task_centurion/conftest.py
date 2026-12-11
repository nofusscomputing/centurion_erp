import pytest

from centurion.tasks import CenturionTask



@pytest.fixture( scope = 'class')
def test_class():
    yield CenturionTask
