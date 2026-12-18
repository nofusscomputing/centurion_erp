
import json
import os

from datetime import datetime, timezone

from pathlib import Path

from tempfile import TemporaryFile

from typing import Any

import ansible_runner

from centurion.celery import worker

from cohort.models import Event, Job

from .work import CohortWork



class CohortRunner(CohortWork):

    _data_dir: str = None

    @property
    def _extra_vars(self) -> dict:

        return {"message": "Hello from Receptor"}

        # return None


    def __init__(
        self,
        job,
    ) -> None:

        super().__init__(
            job = job,
            work_type = 'runner',
        )

        self._log = self._log.getChild( suffix = 'workrunner' )

        self._build_private_data()



    def __exit__(self, exc_type, exc_value, traceback) -> None:

        for varname in [
            '_data_dir',
        ]:

            setattr(self, varname, None)


        super().__exit__(exc_type, exc_value, traceback)



    def _build_private_data(self) -> None:

        self._update_job( status = Job.StatusChoices.SETUP )

        pwd = os.getenv('PWD')

        self._data_dir = f"{str(pwd).replace('/app', '')}" \
            '/zz-receptor-testing.tmp.zz/ansible-runner-private-dir'

        default_env_vars = {
            # removes: `[WARNING]: Host 'localhost' is using the discovered Python interpreter`
            # and that it can change
            "ANSIBLE_PYTHON_INTERPRETER": "auto_silent",

            # Will be required for a host cohort
            # "ANSIBLE_HOME": "~/ansible.cfg",
        }

        default_inventory = {
            "all":{
                "hosts":{
                    "a-bb-ccc-dddd":{
                        "ansible_connection": "local"
                    },
                    "a-0191406":{
                        "ansible_connection": "local"
                    }
                }
            }
        }

        with open(
            file = f'{self._data_dir}/env/extravars',
            mode="w",
            encoding="utf-8"
        ) as file:

            json.dump(obj=self._extra_vars, fp=file, indent=None)


        with open(
            file = f'{self._data_dir}/env/envvars',
            mode="w",
            encoding="utf-8"
        ) as file:

            json.dump(obj=default_env_vars, fp=file, indent=None)


        default_settings = {}

        with open(
            file = f'{self._data_dir}/env/settings',
            mode="w",
            encoding="utf-8"
        ) as file:

            json.dump(obj=default_settings, fp=file, indent=None)


        with open(
            file = f'{self._data_dir}/inventory/hosts',
            mode="w",
            encoding="utf-8"
        ) as file:

            json.dump(obj=default_inventory, fp=file, indent=None)



    def _clean_private_data_directory(self) -> None:

        self._log.debug( msg = f'Cohort Job {self._job.id} Cleaning job directory' )

        for directory in [ 'env', 'inventory' ]:

            directory = Path(f'{self._data_dir}/{directory}')

            for file in directory.iterdir():

                if file.is_file() or file.is_symlink():

                    self._log.info(
                        msg = f'Cohort Job {self._job.id} removing file {file.name} ' \
                            'from job directory.'
                        )

                    file.unlink()



    def _callback_event_handler(self, event, save_event_files: bool = True) -> bool:


        def del_key(the_dict: dict,key: str) -> dict:

            if the_dict.get(key, None):
                del the_dict[key]


        cohort_event = event.copy()
        cohort_event['job'] = self._job

        del_key(the_dict = cohort_event, key = 'runner_ident')
        del_key(the_dict = cohort_event, key = 'ad_hoc_command_id')
        del_key(the_dict = cohort_event, key = 'pid')


        if cohort_event.get('created', None) is not None:

            timestamp = datetime.fromisoformat(cohort_event["created"])

            if timestamp.tzinfo is None:

                timestamp = timestamp.replace(tzinfo=timezone.utc)

            cohort_event["event_created"] = timestamp.isoformat()

        del_key(the_dict = cohort_event, key = 'created')


        if cohort_event.get('event_data', None) is not None:

            cohort_event['host_name'] = cohort_event['event_data'].get('host', '')


        event = Event.objects.create(
            **cohort_event,
        )

        match cohort_event['event']:

            case Event.EventChoices.RUNNER_ON_UNREACHABLE:

                self._log.error(
                    msg = f"Cohort Job {self._job.id} Unable to reach host " \
                        f"{cohort_event['host_name']}"
                )

            case Event.EventChoices.RUNNER_ON_FAILED:

                self._log.error(
                    msg = f"Cohort Job {self._job.id} Task failed for host " \
                        f"{cohort_event['host_name']}"
                )


        return save_event_files



    def _callback_status_handler(self, status_data, runner_config) -> None:

        status = status_data.get('status', '-a_value-that_will-never_exist-')

        if status != '-a_value-that_will-never_exist-':

            if status_data['status'] in [
                'failed',
                'running',
                'starting',
                'successful'
            ]:

                self._update_job( status = status_data['status'] )

                self._log.info(
                    msg = f"Cohort Job {self._job.id} Cohort status changed to " \
                        f"{status_data['status']}"
                )



    def _callback_finished_callback(self, runner):

        self._log.info( msg = f'Cohort Job {self._job.id} Job Finished.' )
        #
        # ToDo: Process Facts cache of ALL hosts
        #
        # fact_cache = (
        #     Path(self._data_dir)
        #     / "artifacts"
        #     / self._ident
        #     / "fact_cache"
        # )

        # import traceback
        # for fact_file in fact_cache.iterdir():

        #     if fact_file.is_file():

        #         with fact_file.open(encoding="utf-8") as file:

        #             facts = json.load(file)


        #         hostname = str(fact_file.name).split('_')[1]

        #         print("\n\n")
        #         print(f"{hostname}: {facts}")

        #         print("***********************************************************************")


        self._clean_private_data_directory()

        events = self._job.events.exclude( parent_uuid = None )

        if len(events):

            self._log.debug( msg = f'Cohort Job {self._job.id} linking parent_uuid to db entry.' )

        for event in events:

            parent_event = self._job.events.model.objects.filter( uuid = event.parent_uuid )

            if len(parent_event) == 1:

                parent_event = parent_event.first()

                event.parent = parent_event
                event.parent_uuid = None
                event.save()



    def process(self) -> tuple[str | Any, Any | int | None]:

        self._log.info( msg = f'Cohort Job {self._job.id} processing job results.' )

        with self.results() as stream:

            processor = ansible_runner.interface.run(
                private_data_dir = self._data_dir,
                streamer = "process",
                ident = self._ident,
                _input = stream,
                quiet = True,
                event_handler = self._callback_event_handler,
                status_handler = self._callback_status_handler,
                finished_callback = self._callback_finished_callback,
            )

        return processor.status, processor.rc



    def run(
        self,
        ident,
        playbook: str | None = None,
        module: str | None = None,
        module_args: str | None = None,
        data: Any = None,
        host_pattern: str = "localhost",
    ) -> dict:

        self._ident = ident

        if playbook is not None and (
            module is not None
            or module_args is not None
            or data is not None
        ):
            raise ValueError(
                "playbook and ad-hoc module execution are mutually exclusive"
            )

        if playbook is None:

            if module is None:

                module = "ansible.builtin.debug"
                module_args = json.dumps({"msg": data})

            elif module_args is None and module == "ansible.builtin.debug":

                module_args = json.dumps({"msg": data})


        payload = self.transmit(
            playbook = playbook,
            module = module,
            module_args = module_args,
            host_pattern = host_pattern,
        )

        self.submit( payload = payload )

        status, rc = self.process()

        return {
            "job_id": self._job.id,
            "rc": rc,
            "status": status,
            "unit_id": self._unit_id,
        }



    def transmit(
        self,
        playbook: str | None,
        module: str | None,
        module_args: str | None,
        host_pattern: str,
    ) -> bytes:

        self._log.info( msg = f'Cohort Job {self._job.id} Sending job data to cohort.' )

        self._update_job( status = Job.StatusChoices.SYNC )

        with TemporaryFile(mode="w+b") as transmitted:

            transmitter = ansible_runner.interface.run(
                private_data_dir=self._data_dir,
                playbook=playbook,
                ident = self._ident,
                module=module,
                module_args=module_args,
                host_pattern=host_pattern,
                streamer="transmit",
                _output=transmitted,
            )

            transmitter.run()

            transmitted.seek(0)

            self._update_job( status = Job.StatusChoices.PENDING )

            return transmitted.read()
