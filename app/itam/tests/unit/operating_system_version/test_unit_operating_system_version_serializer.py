import pytest

from rest_framework.exceptions import ValidationError

from centurion_erp.api.serializers.common import CommonModelSerializer
from centurion_erp.api.tests.unit.test_unit_serializer import (
    SerializerTestCases
)

from centurion_erp.centurion.tests.abstract.mock_view import MockView



@pytest.mark.model_operatingsystemversion
class OperatingSystemVersionSerializerTestCases(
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



    @pytest.mark.regression
    def test_serializer_create_calls_model_full_clean(self,
        kwargs_api_create, mocker, model, model_serializer, request_user
    ):

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        mock_view.kwargs = {
            'operating_system_id': kwargs_api_create['operating_system']
        }

        serializer = model_serializer['model'](
            context = {
                'request': mock_view.request,
                'view': mock_view,
            },
            data = kwargs_api_create
        )

        serializer.is_valid(raise_exception = True)

        full_clean = mocker.spy(model, 'full_clean')

        serializer.save()

        full_clean.assert_called_once()



    @pytest.mark.regression
    def test_serializer_create_calls_model_full_clean(self,
        kwargs_api_create, mocker, model, model_serializer, request_user,
    ):
        """ Serializer Check

        Confirm that using valid data the object validates without exceptions.
        """

        mocker.patch.object(request_user, 'has_perm', return_value = True)

        mocker.patch.object(request_user, 'has_perms', return_value = True)

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        mock_view.kwargs = {
            'operating_system_id': kwargs_api_create['operating_system']
        }

        serializer = model_serializer['model'](
            context = {
                'request': mock_view.request,
                'view': mock_view,
            },
            data = kwargs_api_create
        )

        serializer.is_valid(raise_exception = True)

        full_clean = mocker.spy(model, 'full_clean')

        serializer.save()

        full_clean.assert_called_once()




class OperatingSystemVersionSerializerInheritedCases(
    OperatingSystemVersionSerializerTestCases
):
    pass



@pytest.mark.module_itam
class OperatingSystemVersionSerializerPyTest(
    OperatingSystemVersionSerializerTestCases
):
    pass