import pytest

from celery import Task

from pytest_simplified.suites.attributes import (
    ClassAttributesTestCases,
)
from pytest_simplified.suites.functions import (
    ClassFunctionsTestCases
)

from centurion_erp.centurion import celery_app
from centurion_erp.centurion.tasks import CenturionTask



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



    def test_function_call_calls_base_centurion_task_run(self, test_class, mocker):
        """ Ensure function called

        Ensure base class function of same name is called.
        """

        parent = mocker.patch.object(CenturionTask, 'run')

        test_class().run()


        parent.assert_called_once()



    def test_function_call_calls_base_centurion_task_before_start(self, test_class, mocker):
        """ Ensure function called

        Ensure base class function of same name is called.
        """

        parent = mocker.patch.object(CenturionTask, 'before_start')

        test_class().before_start(
            task_id = None,
            args = None,
            kwargs = None,
        )

        parent.assert_called_once()



    def test_function_call_calls_base_centurion_task_on_success(self, test_class, mocker):
        """ Ensure function called

        Ensure base class function of same name is called.
        """

        parent = mocker.patch.object(CenturionTask, 'on_success')

        test_class().on_success(
            retval = None,
            task_id = None,
            args = None,
            kwargs = None,
        )

        parent.assert_called_once()



    def test_function_call_calls_base_centurion_task_on_retry(self, test_class, mocker):
        """ Ensure function called

        Ensure base class function of same name is called.
        """

        parent = mocker.patch.object(CenturionTask, 'on_retry')

        test_class().on_retry(
            exc = None,
            task_id = None,
            einfo = None,
            args = None,
            kwargs = None,
        )

        parent.assert_called_once()



    def test_function_call_calls_base_centurion_task_on_failure(self, test_class, mocker):
        """ Ensure function called

        Ensure base class function of same name is called.
        """

        parent = mocker.patch.object(CenturionTask, 'on_failure')

        test_class().on_failure(
            exc = None,
            task_id = None,
            einfo = None,
            args = None,
            kwargs = None,
        )

        parent.assert_called_once()



    def test_function_call_calls_base_centurion_task_after_return(self, test_class, mocker):
        """ Ensure function called

        Ensure base class function of same name is called.
        """

        parent = mocker.patch.object(CenturionTask, 'after_return')

        test_class().after_return(
            status = None,
            retval = None,
            task_id = None,
            einfo = None,
            args = None,
            kwargs = None,
        )

        parent.assert_called_once()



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

        assert 'centurion_erp.centurion.celery.DebugTask' in celery_app.tasks



    def test_function_call_calls_base_run(self, test_class, mocker):
        """ Ensure function called

        Ensure base class function of same name is called. The base must raise
        an exception. This is to let a developer know that they must write the
        task.
        """

        parent = mocker.spy(Task, 'run')

        with pytest.raises(NotImplementedError):

            test_class().run()


        parent.assert_called_once()



    def test_function_call_no_base_call_before_start(self, test_class, mocker):
        """ Ensure function not called

        Ensure base class function of same name is not called. If it's called
        then the functionality may change.
        """

        parent = mocker.patch.object(Task, 'before_start')

        test_class().before_start(
            task_id = None,
            args = None,
            kwargs = None,
        )

        parent.assert_not_called()



    def test_function_call_no_base_call_on_success(self, test_class, mocker):
        """ Ensure function not called

        Ensure base class function of same name is not called. If it's called
        then the functionality may change.
        """

        parent = mocker.patch.object(Task, 'on_success')

        task_class = test_class()

        task_class.before_start(
            task_id = None,
            args = None,
            kwargs = None
        )

        task_class.on_success(
            retval = None,
            task_id = None,
            args = None,
            kwargs = None,
        )

        parent.assert_not_called()



    def test_function_call_no_base_call_on_retry(self, test_class, mocker):
        """ Ensure function not called

        Ensure base class function of same name is not called. If it's called
        then the functionality may change.
        """

        parent = mocker.patch.object(Task, 'on_retry')

        task_class = test_class()

        task_class.before_start(
            task_id = None,
            args = None,
            kwargs = None
        )

        task_class.on_retry(
            exc = None,
            task_id = None,
            einfo = None,
            args = None,
            kwargs = None,
        )

        parent.assert_not_called()



    def test_function_call_no_base_call_on_failure(self, test_class, mocker):
        """ Ensure function not called

        Ensure base class function of same name is not called. If it's called
        then the functionality may change.
        """

        parent = mocker.patch.object(Task, 'on_failure')

        task_class = test_class()

        task_class.before_start(
            task_id = None,
            args = None,
            kwargs = None
        )

        task_class.on_failure(
            exc = None,
            task_id = None,
            einfo = None,
            args = None,
            kwargs = None,
        )

        parent.assert_not_called()



    def test_function_call_no_base_call_after_return(self, test_class, mocker):
        """ Ensure function not called

        Ensure base class function of same name is not called. If it's called
        then the functionality may change.
        """

        parent = mocker.patch.object(Task, 'after_return')

        task_class = test_class()

        task_class.before_start(
            task_id = None,
            args = None,
            kwargs = None
        )

        task_class.after_return(
            status = None,
            retval = None,
            task_id = None,
            einfo = None,
            args = None,
            kwargs = None,
        )

        parent.assert_not_called()
