import pytest

from django.test import TestCase

from centurion_erp.access.tests.functional.contact.test_functional_contact_metadata import (
    ContactMetadataInheritedCases
)

from centurion_erp.human_resources.models.employee import Employee



@pytest.mark.model_employee
class EmployeeMetadataTestCases(
    ContactMetadataInheritedCases,
):

    add_data: dict = {
        'employee_number': 123456,
    }

    kwargs_create_item: dict = {
        'employee_number': 1234568,
    }

    kwargs_create_item_diff_org: dict = {
        'employee_number': 1234567,
    }

    model = Employee



class EmployeeMetadataInheritedCases(
    EmployeeMetadataTestCases,
):

    model = None

    kwargs_create_item: dict = {}

    kwargs_create_item_diff_org: dict = {}



@pytest.mark.module_human_resources
class EmployeeMetadataTest(
    EmployeeMetadataTestCases,
    TestCase,

):
    pass