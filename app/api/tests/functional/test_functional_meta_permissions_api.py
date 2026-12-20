import pytest

from django.apps import apps
from django.conf import settings
from django.utils.module_loading import import_string

from centurion_erp.api.tests.functional.test_functional_exception_capture_api import (
    APIExceptionsInheritedCases
)
from centurion_erp.api.tests.functional.test_functional_permissions_api import (
    APIPermissionsInheritedCases
)

from centurion_erp.centurion.tests.helpers import get_models

from centurion_erp.core.mixins.centurion import Centurion
from centurion_erp.core.models.audit import CenturionAudit
from centurion_erp.core.models.centurion_notes import CenturionModelNote
from centurion_erp.core.models.model_tickets import ModelTicket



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





def model(self, model__model_name, clean_model_from_db):

    yield model__model_name

    clean_model_from_db(model__model_name)


def model_kwargs(self, request, kwargs__model_name):

    kwargs = kwargs__model_name

    request.cls.kwargs_create_item = kwargs

    yield kwargs

    if hasattr(request.cls, 'kwargs_create_item'):
        del request.cls.kwargs_create_item


exclude_model_from_test = [
    'ConfigGroupHosts',    # No API Endpoint
]


class APIPermissionsTestCases(
    APIExceptionsInheritedCases,
    APIPermissionsInheritedCases
):
    """API Permission Test Cases

    This test suite is dynamically created for `Centurion` sub-classes.
    Each `Centurion` must ensure their model fixture exists in
    `tests/fixtures/model_<model_name>` with fixtures `model_<model_name>` and
    `kwargs_<model_name>` defined.
    """
    pass


for centurion_model in get_models(
                        excludes_model_classes = [
                            CenturionAudit,
                            CenturionModelNote,
                            ModelTicket
                        ]
):

    if(
        not issubclass(centurion_model, Centurion)
        or centurion_model == Centurion
        or centurion_model._meta.object_name in exclude_model_from_test
    ):
        continue

    model_name = centurion_model._meta.model_name
    cls_name: str = f"{centurion_model._meta.object_name}APIPermissionsPyTest"

    inc_classes = (APIPermissionsTestCases,)
    try:

        additional_testcases = import_string(
            dotted_path = 'centurion_erp.' + centurion_model._meta.app_label + '.tests.functional.additional_' +
            centurion_model._meta.model_name + '_permissions_api.AdditionalTestCases'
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
                arg_names = ['model_' + str(centurion_model._meta.model_name), 'clean_model_from_db' ],
                func = model,
                decorator_factory = pytest.fixture,
                decorator_args = {'scope': 'class'}

            ),
            'model_kwargs': make_fixture_with_args(
                arg_names = ['request', f'kwargs_{model_name}' ],
                func = model_kwargs,
                decorator_factory = pytest.fixture,
                decorator_args = {'scope': 'class', 'autouse': True}
            )
        }
    )

    model_mark = f'model_{model_name}'
    dynamic_class = pytest.mark.__getattr__(model_mark)(dynamic_class)
    dynamic_class = pytest.mark.__getattr__('module_'+centurion_model._meta.app_label)(dynamic_class)

    globals()[cls_name] = dynamic_class
