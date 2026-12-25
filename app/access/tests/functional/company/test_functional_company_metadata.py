import pytest

from django.test import TestCase

from centurion_erp.access.models.company_base import Company
from centurion_erp.access.tests.functional.entity.test_functional_entity_metadata import (
    EntityMetadataInheritedCases
)



@pytest.mark.model_company
class CompanyMetadataTestCases(
    EntityMetadataInheritedCases,
):

    add_data: dict = {
        'name': 'Ian1'
    }

    kwargs_create_item: dict = {
        'name': 'Ian2',
    }

    kwargs_create_item_diff_org: dict = {
        'name': 'Ian3',
    }

    model = Company




class CompanyMetadataInheritedCases(
    CompanyMetadataTestCases,
):

    model = None

    kwargs_create_item: dict = {}

    kwargs_create_item_diff_org: dict = {}


    @classmethod
    def setUpTestData(self):

        self.kwargs_create_item = {
            **super().kwargs_create_item,
            **self.kwargs_create_item
        }

        self.kwargs_create_item_diff_org = {
            **super().kwargs_create_item_diff_org,
            **self.kwargs_create_item_diff_org
        }


        super().setUpTestData()



@pytest.mark.module_access
class CompanyMetadataTest(
    CompanyMetadataTestCases,
    TestCase,

):
    pass