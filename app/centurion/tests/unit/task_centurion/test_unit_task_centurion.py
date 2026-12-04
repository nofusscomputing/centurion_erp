import pytest

from celery import Task

from pytest_simplified.suites.attributes import (
    ClassAttributesTestCases,
)
from pytest_simplified.suites.functions import (
    ClassFunctionsTestCases
)

from centurion.tasks import CenturionTask



@pytest.mark.task
class CenturionTaskTestCases(
    ClassAttributesTestCases,
    ClassFunctionsTestCases
):


    @pytest.fixture( scope = 'class')
    def test_class(self, test_class):
        return test_class



    @property
    def parameterized_class_attributes(self):

        return {
            'run': {
                'function': True,
                'arg_names': [ 'self', 'kwargs' ],
            },
            'before_start': {
                'function': True,
                'arg_names': [ 'self', 'task_id', 'args', 'kwargs' ],
            },
            'on_success': {
                'function': True,
                'arg_names': [ 'self', 'retval', 'task_id', 'args', 'kwargs' ],
            },
            'on_retry': {
                'function': True,
                'arg_names': [ 'self', 'exc', 'task_id', 'einfo', 'args', 'kwargs' ],
            },
            'on_failure': {
                'function': True,
                'arg_names': [ 'self', 'exc', 'task_id', 'einfo', 'args', 'kwargs' ],
            },
            'after_return': {
                'function': True,
                'arg_names': [ 'self', 'status', 'retval', 'task_id', 'einfo', 'args', 'kwargs' ],
            },

        }



    def test_is_celery_task(self, test_class):

        assert issubclass(test_class, Task)



class CenturionTaskInheritedCases(
    CenturionTaskTestCases,
):

    def test_is_centurion_task(self, test_class):

        assert issubclass(test_class, CenturionTask)




class CenturionTaskPyTest(
    CenturionTaskTestCases
):
    pass
