from celery import Task

from django.conf import settings

from centurion.logging import CenturionLogger



class CenturionTask(
    Task,
):
    """Base Centurion Task

    Contains all common objects for a task.

    Args:
        Task: Celery Task
    """


    _log: CenturionLogger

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

        self._log = settings.CENTURION_LOG.getChild(
            suffix = 'celery'
        )

        self._log.info( msg = f'{task_id} Task {self.__class__.__name__} starting')



    def on_success(self, retval, task_id, args, kwargs):

        self._log.info( msg = f'{task_id} Task completed Successfully')



    def on_retry(self, exc, task_id, einfo, args, kwargs):
        self._log.info( msg = f'{task_id} Task retry')



    def on_failure(self, exc, task_id, einfo, args, kwargs):

        self._log.error( msg = f'{task_id} Task Failed')



    def after_return(self, status, retval, task_id, einfo, args, kwargs):

        self._log.info( msg = f'{task_id} Task return.')
