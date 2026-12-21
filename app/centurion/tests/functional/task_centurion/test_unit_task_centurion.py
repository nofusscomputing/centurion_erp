import pytest

# from celery import Task

# from centurion_erp.centurion import celery_app



@pytest.mark.task
class CenturionTaskTestCases:


    @pytest.fixture( scope = 'class')
    def test_class(self, test_class):
        return test_class



    @pytest.mark.skip( reason = 'Test to be written' )
    def test_function_after_return_log_entry(self):
        """Check `after_return` function

        This function must create a logging entry that the task returned.
        """
        pass



    @pytest.mark.skip( reason = 'Test to be written' )
    def test_function_before_start_sets_up_logging(self):
        """Check `before_start` function

        This function must setup `._log`
        """
        pass



    @pytest.mark.skip( reason = 'Test to be written' )
    def test_function_on_failure_log_entry(self):
        """Check `on_failure` function

        This function must create a logging entry that the task failed.
        """
        pass



    @pytest.mark.skip( reason = 'Test to be written' )
    def test_function_on_retry_log_entry(self):
        """Check `on_retry` function

        This function must create a logging entry that the task was retried.
        """
        pass



    @pytest.mark.skip( reason = 'Test to be written' )
    def test_function_on_success_log_entry(self):
        """Check `on_success` function

        This function must create a logging entry that the task is complete.
        """
        pass



class CenturionTaskInheritedCases(
    CenturionTaskTestCases,
):

    pass



class CenturionTaskPyTest(
    CenturionTaskTestCases
):
    pass
