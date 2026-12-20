import pytest

from django.apps import apps
from django.conf import settings
from django.core.exceptions import (
    ValidationError
)
from django.db import models
from django.utils.module_loading import import_string

from centurion_erp.centurion.tests.helpers import get_models

from centurion_erp.core.models.model_tickets import ModelTicketMetaModel
from centurion_erp.core.tests.functional.model_tickets.test_functional_model_tickets_model import (
    ModelTicketModelInheritedCases
)


def make_fixture_with_args(arg_names, func, decorator_factory=None, decorator_args=None):
    args_str = ", ".join(arg_names)

    src = f"""
@decorator_factory(**decorator_args)
def _generated(self, {args_str}):
    yield from func(self, {args_str})
"""

    local_ns = {}
    global_ns = {
        "func": func,
        "decorator_factory": decorator_factory,
        "decorator_args": decorator_args,
    }

    exec(src, global_ns, local_ns)
    return local_ns["_generated"]




def model(self, model__model_name):

    yield self.test_model



exclude_model_from_test = [
    'ConfigGroupHosts',    # No API Endpoint
]


class ModelTicketMetaModelTestCases(
    ModelTicketModelInheritedCases
):
    """API Permission Test Cases

    This test suite is dynamically created for `Centurion` sub-classes.
    Each `Centurion` must ensure their model fixture exists in
    `tests/fixtures/model_<model_name>` with fixtures `model_<model_name>` and
    `kwargs_<model_name>` defined.
    """


    @pytest.fixture( scope = 'class', autouse = True)
    def model_kwargs(self, django_db_blocker,
        request, kwargs_modelticketmetamodel, model_contenttype,
        model, organization_one
    ):

        model_objs = []
        def factory( model_objs = model_objs, model = model):

            model_kwargs = kwargs_modelticketmetamodel()

            with django_db_blocker.unblock():

                ticket_model_class =  apps.get_model(
                    app_label = model._meta.app_label,
                    model_name = str( model._meta.object_name )[0:len(model._meta.object_name)-6]
                )

                ticket_model = request.getfixturevalue(
                    # 'model_' + request.cls.ticket_model_class._meta.model_name
                    'model_' + ticket_model_class._meta.model_name
                )

                ticket_model_kwargs = request.getfixturevalue(
                    'kwargs_' + ticket_model._meta.model_name
                )()


                content_type = model_contenttype.objects.filter(
                    app_label = model._meta.app_label,
                    model = model._meta.model_name
                ).first()

                model_kwargs['content_type'] = content_type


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

                model_objs += [ model ]

                for key, value in kwargs_many_to_many.items():

                    field = getattr(model, key)

                    for entry in value:

                        field.add(entry)


            if ticket_model_class._meta.model_name == 'tenant':
                model_kwargs['organization'] = organization_one
                model_kwargs['model'] = organization_one

            else:

                model_kwargs.update({
                    'model': model
                })

            request.cls.kwargs_create_item = model_kwargs

            return model_kwargs

        yield factory

        with django_db_blocker.unblock():

            for obj in model_objs:
                try:
                    obj.delete()
                except Exception:
                    pass



    @pytest.mark.regression
    def test_single_ticket_for_model(self, created_model, model):
        """Test row Unique
        
        Must only be able to assing a ticket to a model once.
        """

        with pytest.raises(ValidationError):

            model.objects.create(
                model = created_model.model,
                ticket = created_model.ticket
            )





for centurion_model in get_models(
                        excludes = [
                            'centurionaudit',
                            'history',
                            'centurionmodelnote',
                            'notes'
                        ],
                        only_class = ModelTicketMetaModel,
):

    model_name = centurion_model._meta.model_name

    if(
        not issubclass(centurion_model, ModelTicketMetaModel)
        and not model_name.endswith('ticket')
        and not len(model_name) > 6
    ):
        continue

    cls_name: str = f"{centurion_model._meta.object_name}ModelPyTest"

    inc_classes = (ModelTicketMetaModelTestCases,)
    try:

        additional_testcases = import_string(
            dotted_path = 'centurion_erp.' + centurion_model._meta.app_label + '.tests.functional.additional_' +
            centurion_model._meta.model_name + '_model_tickets_model.AdditionalTestCases'
        )

        inc_classes = (additional_testcases, *inc_classes)

    except Exception as ex:
        additional_testcases = None


    dynamic_class = type(
        cls_name,
        inc_classes,
        {
            '__module__': 'centurion_erp.api.tests.functional.test_functional_meta_permissions_api',
            '__qualname__': cls_name,
            'model': make_fixture_with_args(
                arg_names = ['model_modelticketmetamodel' ],
                func = model,
                decorator_factory = pytest.fixture,
                decorator_args = {'scope': 'class'}

            ),
            'test_model': centurion_model,
        }
    )

    dynamic_class = pytest.mark.__getattr__('tickets')(dynamic_class)
    dynamic_class = pytest.mark.__getattr__(
        'module_'+centurion_model._meta.app_label
    )(dynamic_class)

    globals()[cls_name] = dynamic_class
