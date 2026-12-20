import pytest

from django.db import models

from centurion_erp.core.tests.unit.centurion_abstract.test_unit_centurion_abstract_model import (
    CenturionAbstractTenancyModelInheritedCases
)



@pytest.mark.model_itassetmodel
class ITAssetModelModelTestCases(
    CenturionAbstractTenancyModelInheritedCases
):


    @property
    def parameterized_class_attributes(self):

        return {
            '_is_submodel': {
                'value': False
            },
            'model_tag': {
                'type': str,
                'value': 'itasset_model'
            },
        }


    @property
    def parameterized_model_fields(self):

        return {
        'name': {
            'blank': False,
            'default': models.fields.NOT_PROVIDED,
            'field_type': models.CharField,
            'length': 50,
            'null': False,
            'unique': True,
        },
        'device_type': {
            'blank': True,
            'default': models.fields.NOT_PROVIDED,
            'field_type': models.ForeignKey,
            'null': True,
            'unique': False,
        },
        'manufacturer': {
            'blank': True,
            'default': models.fields.NOT_PROVIDED,
            'field_type': models.ForeignKey,
            'null': True,
            'unique': False,
        },
        'imei': {
            'blank': True,
            'default': False,
            'field_type': models.BooleanField,
            'null': False,
        },
        'mac_address': {
            'blank': True,
            'default': False,
            'field_type': models.BooleanField,
            'null': False,
        },
        'puk': {
            'blank': True,
            'default': False,
            'field_type': models.BooleanField,
            'null': False,
        },
        'puk_pin': {
            'blank': True,
            'default': False,
            'field_type': models.BooleanField,
            'null': False,
        },
        'serial_number': {
            'blank': True,
            'default': False,
            'field_type': models.BooleanField,
            'null': False,
        },
    }



    def test_function__str__has_manufacturer(self,
        model, model_kwargs,
    ):
        """Test model function
        
        Ensure that if manufacturer exists that it is used in model
        stringify.
        """

        test_model = model( **model_kwargs() )

        assert str(test_model).startswith(test_model.manufacturer.name)



    def test_function__str__no_manufacturer(self,
        model, model_kwargs,
    ):
        """Test model function
        
        Ensure that if there is not manufacturer that it is not used in model
        stringify.
        """

        kwargs = model_kwargs()
        del kwargs['manufacturer']

        test_model = model( **kwargs )

        assert test_model.name == str(test_model)



    def test_function_clean_global_org(self, mocker,
        model, model_kwargs, organization_three
    ):
        """Test model function
        
        Ensure that if there is as global organization specified, that the
        software model is updated to this organization if device model is set
        to global.
        """

        class MockAppSettings:

            it_asset_model_is_global = True

            device_type_is_global = True

            global_organization = organization_three

            manufacturer_is_global = True


        app_settings = mocker.patch('centurion_erp.settings.models.app_settings.AppSettings.objects', return_value=MockAppSettings() )
        app_settings.get.return_value=MockAppSettings()

        kwargs = model_kwargs()
        
        original_tenancy = kwargs['organization']

        assert original_tenancy != organization_three, \
            'Global tenancy must be different to the kwargs tenancy for the test to function.'

        test_model = model( **kwargs )

        test_model.full_clean()

        assert test_model.organization == organization_three



class ITAssetModelModelInheritedCases(
    ITAssetModelModelTestCases,
):
    pass



@pytest.mark.module_itam
class ITAssetModelModelPyTest(
    ITAssetModelModelTestCases,
):
    pass
