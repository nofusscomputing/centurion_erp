from centurion_erp.centurion import celery_app

from centurion_erp.cohort.lib.cohorts import CohortRunner
from centurion_erp.cohort.tasks.cohort_runner import CohortRunnerTask



class CohortRunnerDebugTask(CohortRunnerTask):


    def run(self, job_id: int, *args, **kwargs):

        super().run(job_id, *args, **kwargs)

        with CohortRunner(
            job = self.job,
        ) as runner:


            # runner.run(
            #     playbook = self._playbook,
            #     ident = f"Job {job_id}",
            #     host_pattern = self._host_pattern
            # )

            runner.run(
                data = {"message": "Hello from Receptor"},
                ident = f"Job {job_id}",
                host_pattern = self._host_pattern
            )



celery_app.register_task( task = CohortRunnerDebugTask() )
