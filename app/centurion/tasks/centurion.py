from celery import Task



class CenturionTask(
    Task,
):
    """Base Centurion Task

    Contains all common objects for a task.

    Args:
        Task: Celery Task
    """

    priority = 5


    #
    # Built-in Functions / Methods
    #

    def run(self,
        *args,
        **kwargs
    ) -> None:

        super().run( *args, **kwargs )



    #
    # Built-in Handlers
    #

    def before_start(self, task_id, args, kwargs):
        print(f"Hook before_start for Task {task_id} starting with args {args}, and kwargs {kwargs}")
        # This blocks - run() won't start until this returns

    def on_success(self, retval, task_id, args, kwargs):
        print(f"Hook on_success for Task {task_id} succeeded with result: {retval}")
        # Result is already visible to clients at this point

    def on_retry(self, exc, task_id, einfo, args, kwargs):
        print(f"Hook on_retry for Task {task_id} retied: {exc}")

    def on_failure(self, exc, task_id, einfo, args, kwargs):
        print(f"Hook on_failure for Task {task_id} failed: {exc}")
        # Task state is already FAILURE in backend

    def after_return(self, status, retval, task_id, einfo, args, kwargs):
        print(f"Hook after_return for Task {task_id} finished with status: {status}")
        # Always runs last
