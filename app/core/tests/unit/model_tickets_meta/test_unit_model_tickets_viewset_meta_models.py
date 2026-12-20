import importlib
import pytest

from django.apps import apps
from django.conf import settings
from django.db import models

from centurion_erp.centurion.tests.helpers import get_models

from centurion_erp.core.models.audit import CenturionAudit
from centurion_erp.core.models.centurion_notes import CenturionModelNote
from centurion_erp.core.models.model_tickets import ModelTicket
from centurion_erp.core.tests.unit.model_tickets_meta.test_unit_model_tickets_viewset_meta import (
    ModelTicketViewsetMetaInheritedCases
)



class ModelTicketMetaModelsViewSetTestCases(
    ModelTicketViewsetMetaInheritedCases
):
    """Model Ticket Meta Model Test Cases

    This test suite is the base for the dynamic tests that are created
    during pytest discover.
    """


    @property
    def parameterized_class_attributes(self):
        return {
            'model': {
                'value': self.model_class
            },
            'parent_model': {
                'value': self.ticket_model_class
            },
        }


    @pytest.fixture( scope = 'class', autouse = True)
    def model_kwargs(self, django_db_blocker,
        clean_model_from_db, model,
        request, kwargs_modelticketmetamodel, model_contenttype,
    ):

        ticket_model = request.getfixturevalue(
            'model_' + request.cls.ticket_model_class._meta.model_name
        )

        def factory(
            ticket_model = ticket_model,
        ):

            ticket_model_kwargs = request.getfixturevalue(
                'kwargs_' + ticket_model._meta.model_name
            )()

            model_kwargs = kwargs_modelticketmetamodel()

            with django_db_blocker.unblock():

                kwargs_many_to_many = {}

                kwargs = {}

                for key, value in ticket_model_kwargs.items():

                    field = ticket_model._meta.get_field(key)

                    if isinstance(field, models.ManyToManyField):

                        kwargs_many_to_many.update({
                            key: value
                        })

                    else:

                        kwargs.update({
                            key: value
                        })


                model = ticket_model.objects.create( **kwargs )

                for key, value in kwargs_many_to_many.items():

                    field = getattr(model, key)

                    for entry in value:

                        field.add(entry)

            #     kwargs = {}


            model_kwargs.update({
                'model': model
            })

            request.cls.kwargs_create_item = model_kwargs

            return model_kwargs

        yield factory

        clean_model_from_db(ticket_model)
        clean_model_from_db(model)


    @pytest.fixture( scope = 'class' )
    def model(self, request, clean_model_from_db):

        yield request.cls.model_class

        clean_model_from_db(request.cls.model_class)


    @pytest.mark.skip( reason = 'ToDo: Figure out how to dynomagic add note_model instance' )
    def test_model_creation(self, model, user):
        pass


    @pytest.fixture( scope = 'class')
    def model_serializer(self, request):

        model = request.cls.ticket_model_class

        serializer_module = importlib.import_module(
            'centurion_erp.' + model._meta.app_label + '.serializers.' + str(
                'modelticket' +
                '_' +
                model._meta.model_name
            )
        )

        yield {
            'base': getattr(serializer_module, 'BaseSerializer'),
            'model':  getattr(serializer_module, 'ModelSerializer'),
            'view':  getattr(serializer_module, 'ViewSerializer')
        }


    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'viewset requires kwarg `model_name`' )
    def test_view_func_get_serializer_class_create(self, viewset, model_serializer):
        """ Function Test

        Function `get_serializer_class` must return the correct create
        serializer for the model in question.
        """

        view_set = viewset()

        view_set.action = 'create'


        assert view_set.get_serializer_class() == model_serializer['model']



    @pytest.mark.skip( reason = 'test to be written' )
    def test_view_func_get_serializer_class_create_dynamic_serializer(self, viewset, model, model_serializer):
        """ Function Test

        Function `get_serializer_class` must return the correct create
        serializer for the model in question.
        """

        view_set = viewset()

        view_set.action = 'create'

        view_set.kwargs = {
            'model_name': model._meta.model_name
        }


        assert view_set.get_serializer_class() == model_serializer['model']



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'viewset requires kwarg `model_name`' )
    def test_view_func_get_serializer_class_partial_update(self, viewset, model_serializer):
        """ Function Test

        Function `get_serializer_class` must return the correct partial_update
        serializer for the model in question.
        """

        view_set = viewset()

        view_set.action = 'partial_update'


        assert view_set.get_serializer_class() == model_serializer['model']



    @pytest.mark.skip( reason = 'test to be written' )
    def test_view_func_get_serializer_class_partial_update_dynamic_serializer(self,
        viewset, model, model_kwargs, model_serializer, mocker,
    ):
        """ Function Test

        Function `get_serializer_class` must return the correct partial_update
        serializer for the model in question.
        """

        view_set = viewset()

        view_set.action = 'partial_update'

        view_set.kwargs = {
            'model_name': model._meta.model_name
        }

        serializer = view_set.get_serializer_class()(
            context={
                'view': view_set,
                'request': mocker.Mock()
            }
        )

        kwargs = model_kwargs()
        kwargs['pk'] = 55
        kwargs['id'] = kwargs['pk']
        tester = serializer.to_representation(instance = model( **kwargs ))


        assert view_set.get_serializer_class() == model_serializer['model']



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'viewset requires kwarg `model_name`' )
    def test_view_func_get_serializer_class_update(self, viewset, model_serializer):
        """ Function Test

        Function `get_serializer_class` must return the correct update
        serializer for the model in question.
        """

        view_set = viewset()

        view_set.action = 'update'


        assert view_set.get_serializer_class() == model_serializer['model']



    @pytest.mark.skip( reason = 'test to be written' )
    def test_view_func_get_serializer_class_update_dynamic_serializer(self, viewset, model, model_serializer):
        """ Function Test

        Function `get_serializer_class` must return the correct update
        serializer for the model in question.
        """

        view_set = viewset()

        view_set.action = 'update'

        view_set.kwargs = {
            'model_name': model._meta.model_name
        }


        assert view_set.get_serializer_class() == model_serializer['model']



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'viewset requires kwarg `model_name`' )
    def test_view_func_get_serializer_class_view(self, viewset, model_serializer):
        """ Function Test

        Function `get_serializer_class` must return the correct view serializer
        for the model in question
        """

        view_set = viewset()

        view_set.action = 'list'


        assert view_set.get_serializer_class() == model_serializer['view']



    @pytest.mark.skip( reason = 'test to be written' )
    def test_view_func_get_serializer_class_view_dynamic_serializer(self, viewset, model, model_serializer):
        """ Function Test

        Function `get_serializer_class` must return the correct view serializer
        for the model in question
        """

        view_set = viewset()

        view_set.action = 'list'

        view_set.kwargs = {
            'model_name': model._meta.model_name
        }


        assert view_set.get_serializer_class() == model_serializer['view']




for model in get_models(
    excludes = [
        'manufacturer'
    ],
    only_class = ModelTicket
):

    if model()._base_model is model:
        continue


    cls_name: str = f"{model._meta.object_name}MetaModelViewSetPyTest"

    dynamic_class = type(
        cls_name,
        (ModelTicketMetaModelsViewSetTestCases,),
        {
            'ticket_model_class': apps.get_model(
                app_label = model._meta.app_label,
                model_name = str( model._meta.object_name )[0:len(model._meta.object_name)-6]
            ),
            'model_class': model
        }
    )

    dynamic_class = pytest.mark.__getattr__(
        'model_' + str(model._meta.model_name)[0:len(model._meta.model_name)-6])(dynamic_class)
    dynamic_class = pytest.mark.__getattr__('module_' + model._meta.app_label)(dynamic_class)

    globals()[cls_name] = dynamic_class
