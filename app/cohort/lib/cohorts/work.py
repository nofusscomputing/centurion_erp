
from contextlib import contextmanager

from io import BytesIO

from typing import BinaryIO, Iterator, Literal

from django.conf import settings

from receptorctl import ReceptorControl

from centurion_erp.centurion.logging import CenturionLogger

from centurion_erp.cohort.models import Job



class CohortWork:


    _job = None

    _log: CenturionLogger = None


    @property
    def _node(self) -> str:

        return "peer"

        # return None



    _receptor: ReceptorControl = None

    _results: BytesIO = None


    @property
    def _socket_address(self) -> str:

        return "/tmp/hub.sock"



    _work_type: Literal['debug', 'runner'] = None



    def __init__(
        self,
        job,
        work_type: Literal["echo", "runner"],
    ) -> None:

        if work_type == None:

            raise Exception('worktype must be set.')

        if job == None:

            raise Exception('Cohort Job must be specified.')

        self._log = settings.CENTURION_LOG.getChild(
            suffix = 'cohort'
        ).getChild( suffix = 'work' )


        self._job = job

        self._work_type = work_type

        self._receptor = ReceptorControl( socketaddress = self._socket_address )



    @contextmanager
    def results(self) -> Iterator[BinaryIO]:

        self._log.info( msg = f'Cohort Job {self._job.id} Fetching work results.' )

        try:
            stream = self._receptor.get_work_results(self._unit_id)

        except Exception:
            self._receptor.close()
            raise

        try:
            yield stream

        finally:
            stream.close()



    def run(self, payload: bytes = b"") -> dict:

        self.submit( payload = payload )

        with self.results() as stream:

            output = stream.read()


        return {
            "job_id": self._job.id,
            "output": output.decode( encoding = "utf-8" ),
            "unit_id": self._unit_id,
        }



    def submit(self, payload: bytes) -> None:

        self._log.info( msg = f'Cohort Job {self._job.id} Submitting to Cohort' )

        submission = self._receptor.submit_work(
            worktype = self._work_type,
            node = self._node,
            payload = payload,
        )

        self._unit_id = submission["unitid"]

        self._job.unit_id = self._unit_id
        self._job.save()



    def close(self) -> None:
        self._receptor.close()



    def _update_job(self, status: Job.StatusChoices):

        self._job.status = status
        self._job.save()



    def __enter__(self):
        return self



    def __exit__(self, exc_type, exc_value, traceback) -> None:

        self.close()

        for varname in [
            '_job',
            '_log',
            '_receptor',
            '_results',
            '_work_type',
        ]:

            setattr(self, varname, None)
