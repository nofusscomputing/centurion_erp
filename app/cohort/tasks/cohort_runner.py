from centurion_erp.cohort.tasks.cohort import CohortTask



class CohortRunnerTask(CohortTask):
    """Cohort Celery Runner Task Base"""


    @property
    def _host_pattern(self) -> str:

        return 'all'


    @property
    def _playbook(self) -> str:

        return 'testing.yaml'


    def run(self, job_id: int, *args, **kwargs):

        super().run(job_id, *args, **kwargs)
