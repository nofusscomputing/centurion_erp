import pytest

from django.test import TestCase

from centurion_erp.access.models.tenant import Tenant

from centurion_erp.api.tests.abstract.test_metadata_functional import MetadataAttributesFunctional

from centurion_erp.devops.models.software_enable_feature_flag import SoftwareEnableFeatureFlag

from centurion_erp.itam.models import Software




@pytest.mark.model_featureflag
class ViewSetBase(
    MetadataAttributesFunctional,
):

    model = SoftwareEnableFeatureFlag

    app_namespace = 'v2'
    
    url_name = '_api_softwareenablefeatureflag'

    change_data = {'enabled': False}

    delete_data = {}

    @classmethod
    def setUpTestData(self):
        """Setup Test

        1. Create an organization for user and item
        . create an organization that is different to item
        2. Create a team
        3. create teams with each permission: view, add, change, delete
        4. create a user per team
        """

        self.add_organization = Tenant.objects.create(name='add_organization')

        super().presetUpTestData()

        super().setUpTestData()

        software = Software.objects.create(
            organization = self.organization,
            name = 'soft',
        )


        self.global_org_item = self.model.objects.create(
            organization = self.global_organization,
            software = software,
            enabled = True
        )


        self.item = self.model.objects.create(
            organization = self.organization,
            software = software,
            enabled = True
        )

        self.url_kwargs = {
            'software_id': software.id,
        }

        self.url_view_kwargs = {
            'software_id': software.id,
            'pk': self.item.id
        }


        self.other_org_item = self.model.objects.create(
            organization = self.different_organization,
            software = software,
            enabled = True
        )


        self.software_add = Software.objects.create(
            organization = self.add_organization,
            name = 'soft add',
        )

        self.add_data = {
            'enabled': True,
            'organization': self.add_organization.id,
            'software': self.software_add.id,
        }



@pytest.mark.module_devops
class Metadata(
    ViewSetBase,
    TestCase
):


    def test_method_options_request_detail_data_key_layout_dicts_key_exists_name(self):
        pytest.xfail( reason = 'Model not intended to be displayed in detail view it should be displayed as a table in software detail view')


    def test_method_options_request_detail_data_key_layout_dicts_key_exists_sections(self):
        pytest.xfail( reason = 'Model not intended to be displayed in detail view it should be displayed as a table in software detail view')


    def test_method_options_request_detail_data_key_layout_dicts_key_type_name(self):
        pytest.xfail( reason = 'Model not intended to be displayed in detail view it should be displayed as a table in software detail view')


    def test_method_options_request_detail_data_key_layout_dicts_key_type_sections(self):
        pytest.xfail( reason = 'Model not intended to be displayed in detail view it should be displayed as a table in software detail view')


    def test_method_options_request_detail_data_key_layout_is_list_of_dict(self):
        pytest.xfail( reason = 'Model not intended to be displayed in detail view it should be displayed as a table in software detail view')
