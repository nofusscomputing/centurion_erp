import pytest

# from django.core.exceptions import ValidationError
from rest_framework.serializers import ValidationError

from centurion_erp.api.tests.unit.test_unit_serializer import (
    SerializerTestCases
)

from centurion_erp.centurion.tests.abstract.mock_view import MockView

from centurion_erp.core.models.model_tickets import (
    ModelTicket
)
from centurion_erp.core.serializers.modelticket import (
    BaseSerializer as _BaseSerializer,
    ModelSerializer as _ModelSerializer,
    ViewSerializer as _ViewSerializer,
)



@pytest.mark.tickets
@pytest.mark.model_modelticket
class ModelTicketSerializerTestCases(
    SerializerTestCases
):

    base_model = ModelTicket


    def test_class_inheritance_modelticket_base(self, model_serializer):
        """Class Test case

        Ensure that the Model serializer inherits from the parent serializer of
        the same name.
        """

        assert issubclass(model_serializer['base'], _BaseSerializer)


    def test_class_inheritance_modelticket_model(self, model_serializer):
        """Class Test case

        Ensure that the Model serializer inherits from the parent serializer of
        the same name.
        """

        assert issubclass(model_serializer['model'], _ModelSerializer)


    def test_class_inheritance_modelticket_view(self, model_serializer):
        """Class Test case

        Ensure that the View serializer inherits from the parent serializer of
        the same name.
        """

        assert issubclass(model_serializer['view'], _ViewSerializer)


    @pytest.mark.regression
    def test_serializer_create_calls_model_full_clean(self):
        pytest.xfail( reason = 'must be a sub-model. test is N/A.' )



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'Serializer is base and all fields marked read-only so serializer cant be used' )
    def test_serializer_create_calls_common_validate(self,
        kwargs_api_create, mocker, model, model_serializer, request_user,
    ):
        """ Serializer Check

        Confirm that when creating an object `validate()` is called.
        """

        mocker.patch.object(request_user, 'has_perm', return_value = True)

        mocker.patch.object(request_user, 'has_perms', return_value = True)

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        serializer = model_serializer['model'](
            context = {
                'request': mock_view.request,
                'view': mock_view,
            },
            data = kwargs_api_create
        )

        full_clean = mocker.spy(CommonModelSerializer, 'validate')

        serializer.is_valid(raise_exception = True)

        serializer.save()

        full_clean.assert_called_once()



    def test_serializer_is_valid(self, kwargs_api_create, model, model_kwargs, model_serializer,
        request_user, mocker,
    ):
        """ Serializer Check

        Confirm that using valid data the object validates without exceptions.
        """

        mocker.patch.object(request_user, 'has_perm', return_value = True)

        mocker.patch.object(request_user, 'has_perms', return_value = True)

        if model._meta.abstract:
            pytest.xfail( reason = 'Model is an abstract model. test not required.' )

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        mock_view.kwargs = {
            'model_name': model_kwargs()['ticket']._meta.model_name,
            'ticket_id': kwargs_api_create['ticket']
        }

        serializer = model_serializer['model'](
            context = {
                'request': mock_view.request,
                'view': mock_view,
            },
            data = kwargs_api_create
        )

        assert serializer.is_valid(raise_exception = True)


    def test_serializer_method_validate_ticket_id(
        self, kwargs_api_create, model, model_kwargs, model_serializer, request_user,
        mocker,
    ):
        """Test serializer method validate
        
        Ensure that when ticket id is passed in kwargs and data that raises an
        exception if they dont match.
        """

        if model._meta.abstract:
            pytest.xfail( reason = 'Model is an abstract model. test not required.' )

        mocker.patch.object(request_user, 'has_perm', return_value = True)

        mocker.patch.object(request_user, 'has_perms', return_value = True)

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        mock_view.kwargs = {
            'model_name': model_kwargs()['ticket']._meta.model_name,
            'ticket_id': int(kwargs_api_create['ticket']) + 1
        }

        serializer = model_serializer['model'](
            context = {
                'request': mock_view.request,
                'view': mock_view,
            },
            data = kwargs_api_create
        )

        with pytest.raises(ValidationError) as exc:
            serializer.is_valid(raise_exception = True)

        assert exc.value.get_codes()['non_field_errors'][0] == 'ticket_id_not_match'



    def test_serializer_method_validate_model_id(
        self, kwargs_api_create, model, model_kwargs, model_serializer, request_user,
        mocker,
    ):
        """Test serializer method validate
        
        Ensure that when model id is passed in kwargs and data that raises an
        exception if they dont match.
        """

        if model._meta.abstract:
            pytest.xfail( reason = 'Model is an abstract model. test not required.' )

        mocker.patch.object(request_user, 'has_perm', return_value = True)

        mocker.patch.object(request_user, 'has_perms', return_value = True)

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        mock_view.kwargs = {
            'model_name': model_kwargs()['model']._meta.model_name,
            'model_id': int(kwargs_api_create['model']) + 1
        }

        serializer = model_serializer['model'](
            context = {
                'request': mock_view.request,
                'view': mock_view,
            },
            data = kwargs_api_create
        )

        with pytest.raises(ValidationError) as exc:
            serializer.is_valid(raise_exception = True)


        assert exc.value.get_codes()['non_field_errors'][0] == 'model_id_not_match'



class ModelTicketSerializerInheritedCases(
    ModelTicketSerializerTestCases
):

    @pytest.mark.regression
    def test_serializer_create_calls_model_full_clean(self,
        kwargs_api_create, mocker, model, model_kwargs, model_serializer, request_user,
    ):

        if model._meta.abstract:
            pytest.xfail( reason = 'Model is an abstract model. test not required.' )


        mocker.patch.object(request_user, 'has_perm', return_value = True)

        mocker.patch.object(request_user, 'has_perms', return_value = True)

        mock_view = MockView(
            user = request_user,
            model = model,
            action = 'create',
        )

        mock_view.kwargs = {
            'model_name': model_kwargs()['ticket']._meta.model_name,
            'ticket_id': kwargs_api_create['ticket']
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




@pytest.mark.module_core
class ModelTicketSerializerPyTest(
    ModelTicketSerializerTestCases
):

    def test_serializer_method_validate_ticket_id(self):
        pytest.xfail( reason = 'this is tested in sub-models and not required to be teted here.' )



    def test_serializer_method_validate_model_id(self):
        pytest.xfail( reason = 'this is tested in sub-models and not required to be teted here.' )
