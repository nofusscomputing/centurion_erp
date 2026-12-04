from celery import Task

from access.models.centurion_user import CenturionUser



class CenturionTask(
    Task,
):
    """Base Centurion Task

    Contains all common objects for a task.

    Args:
        Task: Celery Task
    """

    @property
    def name(self):
        raise NotImplementedError('You must define a name for your task.')



    #
    # Built-in Functions / Methods
    #

    def run(self,
        **kwargs
    ):

        super().run( **kwargs )



    #
    # Built-in Handlers
    #

    def before_start(self, task_id, args, kwargs):
        print(f"Task {task_id} starting with args {args}")
        # This blocks - run() won't start until this returns

    def on_success(self, retval, task_id, args, kwargs):
        print(f"Task {task_id} succeeded with result: {retval}")
        # Result is already visible to clients at this point

    def on_retry(self, exc, task_id, einfo, args, kwargs):
        print(f"Task {task_id} retied: {exc}")

    def on_failure(self, exc, task_id, einfo, args, kwargs):
        print(f"Task {task_id} failed: {exc}")
        # Task state is already FAILURE in backend

    def after_return(self, status, retval, task_id, einfo, args, kwargs):
        print(f"Task {task_id} finished with status: {status}")
        # Always runs last
