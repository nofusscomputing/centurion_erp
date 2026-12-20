import pytest

from centurion_erp.core.mixins.centurion import Centurion



@pytest.fixture( scope = 'class')
def mixin_centurion():

    yield Centurion
