import pytest

from django.db import models

from centurion_erp.access.models.contact import Contact
from centurion_erp.access.tests.unit.person.test_unit_person_model import (
    PersonModelInheritedCases
)



@pytest.mark.model_contact
class ContactModelTestCases(
    PersonModelInheritedCases,
):

    @property
    def parameterized_class_attributes(self):

        return {
            '_is_submodel': {
                'value': True
            },
            '_linked_model_kwargs': {
                'type': tuple,
                'value': (
                    ( 'email', ),
                ),
            },
            'url_model_name': {
                'type': str,
                'value': 'entity'
            }
        }


    @property
    def parameterized_fields(self):

        return {
            'directory': {
                'blank': True,
                'default': True,
                'field_type': models.BooleanField,
                'null': False,
                'unique': False,
            },
            'email': {
                'blank': False,
                'default': models.fields.NOT_PROVIDED,
                'field_type': models.EmailField,
                'null': False,
                'unique': True,
            },
        }



    def test_class_inherits_contact(self, model):
        """ Class inheritence

        Model Must Inherit from Contact
        """

        assert issubclass(model, Contact)



class ContactModelInheritedCases(
    ContactModelTestCases,
):
    """Sub-Ticket Test Cases

    Test Cases for Ticket models that inherit from model Entity
    """
    pass


@pytest.mark.module_access
class ContactModelPyTest(
    ContactModelTestCases,
):
    pass
