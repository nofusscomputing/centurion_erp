import pytest

from rest_framework.exceptions import ValidationError

from centurion_erp.api.tests.unit.test_unit_serializer import (
    SerializerTestCases
)

from centurion_erp.centurion.tests.abstract.mock_view import MockView

from centurion_erp.itam.tests.unit.itam_asset_base.test_unit_asset_base_serializer import (
    ITAMAssetBaseSerializerInheritedCases
)



@pytest.mark.model_itassetmodel
class ITAssetModelBaseSerializerTestCases(
    SerializerTestCases
):

    def test_serializer_validation_no_name(self,
        kwargs_api_create, model, model_serializer, request_user,
    ):
        """Serializer Validation Check

        Ensure that if creating and no name is provided a validation error occurs
        """

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        kwargs = kwargs_api_create.copy()
        del kwargs['name']

        with pytest.raises(ValidationError) as err:

            serializer = model_serializer['model'](
                context = {
                    'request': mock_view.request,
                    'view': mock_view,
                },
                data = kwargs,
            )

            serializer.is_valid(raise_exception = True)

        assert err.value.get_codes()['name'][0] == 'required'




class ITAssetModelSerializerInheritedCases(
    ITAssetModelBaseSerializerTestCases
):
    pass



@pytest.mark.module_itam
class ITAssetModelSerializerPyTest(
    ITAssetModelBaseSerializerTestCases
):
    pass