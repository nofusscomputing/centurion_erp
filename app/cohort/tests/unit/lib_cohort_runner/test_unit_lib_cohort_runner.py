import pytest

from centurion_erp.cohort.tests.unit.lib_cohort_work.test_unit_lib_cohort_work import (
    CohortWorkInheritedCases
)



@pytest.mark.cohort
class CohortRunnerTestCases(
    CohortWorkInheritedCases
):


    @pytest.fixture( scope = 'class')
    def test_class(self, test_class):
        return test_class



    @property
    def parameterized_class_attributes(self):

        return {
            '_data_dir': {
                'type': type(None),
                'value': None
            },
            '_extra_vars': {
                'type': dict,
                'value': {"message": "Hello from Receptor"}
            },
            #
            # Functions: Magic
            #
            '__init__': {
                'function': True,
                'arg_names': [ 'self', 'job' ],
            },
            #
            # Functions: public
            #
            'process': {
                'function': True,
                'arg_names': [ 'self' ],
            },
            'run': {
                'function': True,
                'arg_names': [
                    'self',
                    'ident',
                    'playbook',
                    'module',
                    'module_args',
                    'data',
                    'host_pattern',
                ],
            },
            'transmit': {
                'function': True,
                'arg_names': [
                    'self',
                    'playbook',
                    'module',
                    'module_args',
                    'host_pattern',
                ],
            },
            #
            # Functions: Private
            #
            '_build_private_data': {
                'function': True,
                'arg_names': [ 'self' ],
            },
            '_clean_private_data_directory': {
                'function': True,
                'arg_names': [ 'self' ],
            },
            '_callback_event_handler': {
                'function': True,
                'arg_names': [ 'self', 'event', 'save_event_files' ],
            },
            '_callback_status_handler': {
                'function': True,
                'arg_names': [ 'self', 'status_data', 'runner_config' ],
            },
            '_callback_finished_callback': {
                'function': True,
                'arg_names': [ 'self', 'runner' ],
            },

        }



    def test_function___init___calls_base(self, mocker, test_class):
        """Check `__init__` function
        
        Ensure super is called
        """

        mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork._log')

        mocker.patch('centurion_erp.cohort.lib.cohorts.runner.CohortRunner._build_private_data')

        super_call = mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork.__init__')

        test_class( job = '' )

        super_call.assert_called_once()



    def test_function___init___sets_log(self, mocker, test_class):
        """Check `__init__` function
        
        Ensure super is called
        """

        log_call = mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork._log')

        mocker.patch('centurion_erp.cohort.lib.cohorts.runner.CohortRunner._build_private_data')

        mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork.__init__')

        test_class( job = '' )

        log_call.getChild.assert_called_with( suffix = 'workrunner' )



    def test_function___init___calls__build_private_data(self, mocker, test_class):
        """Check `__init__` function
        
        Ensure _build_private_data is called
        """

        mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork._log')

        private_data_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._build_private_data'
        )

        mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork.__init__')

        test_class( job = '' )

        private_data_call.assert_called_once()



    def test_function___exit___calls__super(self, mocker, test_class):
        """Check `__exit__` function
        
        Ensure super is called
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        super_call = mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork.__exit__')

        with test_class( job = '' ) as cohort:
            pass

        super_call.assert_called_once()



    def test_function___exit___cleans_attr__data_dir(self, mocker, test_class):
        """Check `__exit__` function
        
        Ensure _data_dir is cleaned
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch('centurion_erp.cohort.lib.cohorts.work.CohortWork.__exit__')

        with test_class( job = '' ) as cohort:

            cohort._data_dir = 'somevalue'

        assert cohort._data_dir == None



    @pytest.fixture
    def file_factory(self, mocker):

        def mock_file_open(file, mode='r', **kwargs):
            if mode == 'w':
                return mocker.mock_open().return_value

            if 'extravars' in file:
                return mocker.mock_open(read_data='{ "extravars": "a val" }').return_value

            if 'envvars' in file:
                return mocker.mock_open(read_data='{ "envvars": "b val" }').return_value

            if 'settings' in file:
                return mocker.mock_open(read_data='{ "settings": "c val" }').return_value

            if 'hosts' in file:
                return mocker.mock_open(read_data='{ "hosts": "d val" }').return_value

            return

        yield mock_file_open



    def test_function__build_private_data_calls_update_job_status(self, mocker, test_class,
        model_job, file_factory,
    ):
        """Check `_build_private_data` function
        
        Ensure update_job_status is called
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )

        update_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._update_job'
        )

        open_file_call = mocker.patch(
            'builtins.open',
            side_effect = file_factory,
            create=True
        )

        with test_class( job = '' ) as cohort:

            cohort._build_private_data()


        update_call.assert_called_once_with( status = model_job.StatusChoices.SETUP )

        mocker.stop(open_file_call)



    def test_function__build_private_data_sets_var__data_dir(self, mocker, test_class,
        file_factory
    ):
        """Check `_build_private_data` function
        
        Ensure sets class var _data_dir
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._update_job'
        )

        open_file_call = mocker.patch(
            'builtins.open',
            side_effect = file_factory,
            create=True
        )

        with test_class( job = '' ) as cohort:

            assert cohort._data_dir == None, 'Value must be empty on init.'

            cohort._build_private_data()

            assert isinstance(cohort._data_dir, str)


        mocker.stop(open_file_call)


    @pytest.mark.parametrize(
        'call_order, filepath',
        [
            (0, '/env/extravars'),
            (1, '/env/envvars'),
            (2, '/env/settings'),
            (3, '/inventory/hosts'),
        ]
    )
    def test_function__build_private_data_creates_file_extravars(self, mocker, test_class,
        file_factory, call_order, filepath
    ):
        """Check `_build_private_data` function
        
        Ensure file is created.
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._update_job'
        )

        file_create_calls = mocker.patch(
            'builtins.open',
            side_effect = file_factory,
        )

        with test_class( job = '' ) as cohort:

            assert cohort._data_dir == None, 'Value must be empty on init.'

            cohort._build_private_data()


            assert file_create_calls.call_args_list[call_order].kwargs == {
                'file': f'{cohort._data_dir}{filepath}',
                'mode': "w",
                'encoding': "utf-8"
            }

            mocker.stop(file_create_calls)



    def test_function__callback_event_handler_adds_entry_db(self, mocker, test_class,):
        """Check `_callback_event_handler` function
        
        Ensure event is saved to db
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )

        db_create_call = mocker.patch(
            'centurion_erp.cohort.models.event.Event.objects'
        )

        event_data = {
            'event': 'success',
            'job': '55555',
        }

        with test_class( job = '' ) as cohort:

            assert cohort._data_dir == None, 'Value must be empty on init.'

            cohort._job = '55555'
            cohort._callback_event_handler(
                event = event_data
            )

        db_create_call.create.assert_called_once_with( **event_data)



    def test_function__callback_event_handler_logs_unreachable(self, mocker, test_class,
        model_event,
    ):
        """Check `_callback_event_handler` function
        
        Ensure on "unreachable" status it is logged
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        log_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )

        mocker.patch(
            'centurion_erp.cohort.models.event.Event.objects'
        )

        class MockJob:

            id = 55555


        event_data = {
            'event': str(model_event.EventChoices.RUNNER_ON_UNREACHABLE),
            'host_name': 'localhost',
            'job': MockJob.id,
        }

        with test_class( job = MockJob() ) as cohort:

            cohort._callback_event_handler(
                event = event_data
            )

        log_call.error.assert_called_once()



    def test_function__callback_event_handler_logs_failed(self, mocker, test_class,
        model_event,
    ):
        """Check `_callback_event_handler` function
        
        Ensure on "failed" status it is logged
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        log_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )

        mocker.patch(
            'centurion_erp.cohort.models.event.Event.objects'
        )

        class MockJob:

            id = 55555


        event_data = {
            'event': str(model_event.EventChoices.RUNNER_ON_FAILED),
            'host_name': 'localhost',
            'job': MockJob.id,
        }

        with test_class( job = MockJob() ) as cohort:

            cohort._callback_event_handler(
                event = event_data
            )

        log_call.error.assert_called_once()



    def test_function__callback_event_handler_converts_niave_create(self, mocker, test_class,
        model_event,
    ):
        """Check `_callback_event_handler` function
        
        Ensure that the created date is converted to utc
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )

        db_create_call = mocker.patch(
            'centurion_erp.cohort.models.event.Event.objects'
        )

        class MockJob:

            id = 55555


        event_data = {
            'created': '2026-12-21 01:02:03',
            'event': str(model_event.EventChoices.RUNNER_ON_FAILED),
            'host_name': 'localhost',
            'job': MockJob.id,
        }

        with test_class( job = MockJob() ) as cohort:

            cohort._callback_event_handler(
                event = event_data
            )


        db_create_call.create.call_args.kwargs['event_created'] == '2026-12-21T01:02:03+00:00'



    event_status = [
        'failed',
        'running',
        'starting',
        'successful',
    ]



    @pytest.mark.parametrize(
        'event_status',
        event_status
    )
    def test_function__callback_status_handler_creates_log_entry(self, mocker, test_class,
        event_status,
    ):
        """Check `_callback_status_handler` function
        
        Ensure that on status change a log entry is created
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        log_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._update_job',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )


        class MockJob:

            id = 55555


        status_data = {
            'status': event_status,
        }

        with test_class( job = MockJob() ) as cohort:

            cohort._callback_status_handler(
                status_data = status_data,
                runner_config = '',
            )


        log_call.info.assert_called_once()



    @pytest.mark.parametrize(
        'event_status',
        event_status
    )
    def test_function__callback_status_handler_calls__update_job(self, mocker, test_class,
        event_status,
    ):
        """Check `_callback_status_handler` function
        
        Ensure that on status change the job is updated.
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        update_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._update_job',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )


        class MockJob:

            id = 55555


        status_data = {
            'status': event_status,
        }

        with test_class( job = MockJob() ) as cohort:

            cohort._callback_status_handler(
                status_data = status_data,
                runner_config = '',
            )


        update_call.assert_called_once_with( status = event_status )



    def test_function__callback_finished_callback_logs_finished(self, mocker, test_class):
        """Check `_callback_finished_callback` function
        
        Ensure that a log entry for finished is created.
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        log_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._clean_private_data_directory',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )


        class MockJob:

            id = 55555


        with test_class( job = MockJob() ) as cohort:

            cohort._callback_finished_callback(
                runner = '',
            )


        log_call.info.assert_called_once()



    def test_function__callback_finished_callback_calls__clean_private_data_directory(self,
        mocker, test_class,
    ):
        """Check `_callback_finished_callback` function
        
        Ensure that the private data directory is cleaned.
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        cleanup_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._clean_private_data_directory',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )


        class MockJob:

            id = 55555


        with test_class( job = MockJob() ) as cohort:

            cohort._callback_finished_callback(
                runner = '',
            )


        cleanup_call.assert_called_once()



    def test_function__callback_finished_callback_db_update_events(self,
        mocker, test_class,
    ):
        """Check `_callback_finished_callback` function
        
        On finished, ensure debug log entry for linking parent_uuid.
        """

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.__init__',
            return_value = None
        )

        job_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._job',
        )

        events_call = mocker.patch.object(
            job_call, 'events',
        )

        class MockEvent:

            parent_uuid = 1

            def first(self):
                return self

            def save(self):
                return self

            def __len__(self):
                return 1


        debug_call = mocker.patch.object(
            events_call, 'exclude',
            return_value = [ MockEvent(), ]
        )

        filter_call = mocker.patch.object(
            events_call.model.objects, 'filter',
            return_value = MockEvent()
        )


        log_call = mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._log',
        )

        mocker.patch(
            'centurion_erp.cohort.lib.cohorts.runner.CohortRunner._clean_private_data_directory',
        )

        mocker.patch( 'centurion_erp.cohort.lib.cohorts.runner.CohortRunner.close' )


        class MockJob:

            id = 55555


        with test_class( job = MockJob() ) as cohort:

            cohort._callback_finished_callback(
                runner = '',
            )


        log_call.debug.assert_called_once()



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_process_creates_log_entry(self,
        mocker, test_class,
    ):
        """Check `process` function
        
        Ensure log entry is created when processing job.
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_process_calls_ansible_runner_run_process(self,
        mocker, test_class,
    ):
        """Check `process` function
        
        Ensure `ansible_runner.interface.run` (w/process) is called with the correct args.
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_run_sets_ident(self,
        mocker, test_class,
    ):
        """Check `run` function
        
        Ensure that when run is called it sets param `ident`
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_run_no_playbook_exception(self,
        mocker, test_class,
    ):
        """Check `run` function
        
        Ensure that when no playbook is specified an exception is thrown.
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_run_calls_transmit(self,
        mocker, test_class,
    ):
        """Check `_callbacrun_finished_callback` function
        
        Ensure that the job is transmitted to the worker.
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_run_calls_submit(self,
        mocker, test_class,
    ):
        """Check `run` function
        
        Ensure that the job is submitted to the worker.
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_run_calls_process(self,
        mocker, test_class,
    ):
        """Check `run` function
        
        Ensure that the job is processed.
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_transmit_creates_log(self,
        mocker, test_class,
    ):
        """Check `transmit` function
        
        Ensure that a log entry is created.
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_transmit_calls_update(self,
        mocker, test_class,
    ):
        """Check `transmit` function
        
        Ensure that job update is called
        """
        pass



    @pytest.mark.skip( reason = 'To be written.' )
    def test_function_transmit_calls_ansible_runner_run_transmit(self,
        mocker, test_class,
    ):
        """Check `transmit` function
        
        Ensure that `ansible_runner.interface.run` is called with transmit.
        """
        pass



class CohortRunnerInheritedCases(
    CohortRunnerTestCases,
):
    pass



@pytest.mark.module_cohort
class CohortRunnerPyTest(
    CohortRunnerTestCases
):
    pass