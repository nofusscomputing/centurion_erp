from datetime import datetime, timezone

from django.conf import settings

from centurion_erp.centurion.tasks import CenturionTask

from centurion_erp.cohort.models import Job



class CohortTask(CenturionTask):
    """Cohort Celery Task Base"""

    _job = None
    """The Job object"""


    @property
    def job(self):

        if self._job == None:

            job = Job.objects.get( id = self._job_id )

            if not job.started:

                job.started = datetime.now( tz = timezone.utc ).isoformat()

                job.task = Job.task.field.related_model.objects.get(
                    task_id = self.request.correlation_id
                )

                job.save()


            self._log.info( msg = f'{self.request.correlation_id} Cohort Job is {job.id}')

            self._job = job


        return self._job


    def run(self, job_id: int, *args, **kwargs):

        self._job_id = job_id



    def after_return(self, status, retval, task_id, einfo, args, kwargs):
        super().after_return(status, retval, task_id, einfo, args, kwargs)

        self.job.finished = datetime.now( tz = timezone.utc ).isoformat()

        self.job.save()



    def before_start(self, task_id, args, kwargs):

        super().before_start(task_id, args, kwargs)

        self._log = settings.CENTURION_LOG.getChild(
            suffix = 'cohort'
        ).getChild(
            suffix = 'task'
        ).getChild(
            suffix = str(self.__class__.__name__).lower()
        )
