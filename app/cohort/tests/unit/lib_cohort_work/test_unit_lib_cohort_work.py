import pytest

from pytest_simplified.suites.attributes import (
    ClassAttributesTestCases,
)
from pytest_simplified.suites.functions import (
    ClassFunctionsTestCases
)



@pytest.mark.cohort
class CohortWorkTestCases(
    ClassAttributesTestCases,
    ClassFunctionsTestCases
):


    @pytest.fixture( scope = 'class')
    def test_class(self, test_class):
        return test_class



    @property
    def parameterized_class_attributes(self):

        return {
            '_job': {
                'type': type(None),
                'value': None
            },
            '_log': {
                'type': type(None),
                'value': None
            },
            '_node': {
                'type': str,
                'value': 'peer'
            },
            '_receptor': {
                'type': type(None),
                'value': None
            },
            '_results': {
                'type': type(None),
                'value': None
            },
            '_socket_address': {
                'type': str,
                'value': '/tmp/hub.sock'
            },
            '_work_type': {
                'type': type(None),
                'value': None
            },
            #
            # Functions: Magic
            #
            '__init__': {
                'function': True,
                'arg_names': [ 'self', 'job', 'work_type' ],
            },
            '__enter__': {
                'function': True,
                'arg_names': [ 'self' ],
            },
            '__exit__': {
                'function': True,
                'arg_names': [ 'self', 'exc_type', 'exc_value', 'traceback' ],
            },
            #
            # Functions: public
            #
            'close': {
                'function': True,
                'arg_names': [ 'self' ],
            },
            'results': {
                'function': True,
                'arg_names': [ 'self' ],
            },
            'run': {
                'function': True,
                'arg_names': [ 'self', 'payload' ],
            },
            'submit': {
                'function': True,
                'arg_names': [ 'self', 'payload' ],
            },
            #
            # Functions: Private
            #
            '_update_job': {
                'function': True,
                'arg_names': [ 'self', 'status' ],
            },

        }



    # def test_is_celery_task(self, test_class):

    #     assert issubclass(test_class, Task)



    # @pytest.mark.parametrize(
    # "task_name,task",
    # [
    #         pytest.param(name, task, id=name)
    #         for name, task in celery_app.tasks.items()
    #         if not name.startswith("celery.")
    #     ]
    # )
    # def test_registered_tasks_inherit_centurion_task(self, task_name, task):
    #     """Ensure tasks are CohortWork
    #     The base class for all tasks as part of centurion must be `CohortWork`
    #     """
    #     assert isinstance(task, CohortWork)



class CohortWorkInheritedCases(
    CohortWorkTestCases,
):
    pass




@pytest.mark.module_cohort
class CohortWorkPyTest(
    CohortWorkTestCases
):
    pass