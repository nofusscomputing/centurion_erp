from centurion_erp.centurion import celery_app

from centurion_erp.cohort.lib.cohorts import CohortWork
from centurion_erp.cohort.tasks.cohort import CohortTask



class CohortDebugTask(CohortTask):


    def run(self, job_id: int, *args, **kwargs):

        super().run(job_id, *args, **kwargs)


        with CohortWork(
            job = self.job,
            work_type="echo",
        ) as work:

            work.run( payload = b"'from the code'" )




celery_app.register_task( task = CohortDebugTask() )
