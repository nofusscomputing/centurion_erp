import pytest

from celery import Task

from pytest_simplified.suites.attributes import (
    ClassAttributesTestCases,
)
from pytest_simplified.suites.functions import (
    ClassFunctionsTestCases
)

from centurion import celery_app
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
                'arg_names': [ 'self', 'args', 'kwargs' ],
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



    @pytest.mark.parametrize(
    "task_name,task",
    [
            pytest.param(name, task, id=name)
            for name, task in celery_app.tasks.items()
            if not name.startswith("celery.")
        ]
    )
    def test_registered_tasks_inherit_centurion_task(self, task_name, task):
        """Ensure tasks are CenturionTask
        The base class for all tasks as part of centurion must be `CenturionTask`
        """
        assert isinstance(task, CenturionTask)



class CenturionTaskInheritedCases(
    CenturionTaskTestCases,
):

    def test_is_centurion_task(self, test_class):

        assert issubclass(test_class, CenturionTask)




class CenturionTaskPyTest(
    CenturionTaskTestCases
):


    def test_task_exists_debug(self):
        """ Ensure debug task exists"""

        assert 'centurion.celery.DebugTask' in celery_app.tasks
