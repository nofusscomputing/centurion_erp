import logging
import os

from django.conf import settings

from celery import Celery, signals
from .tasks import CenturionTask

from pathlib import Path

from prometheus_client import multiprocess, start_http_server, REGISTRY

logger = logging.getLogger(__name__)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'centurion_erp.centurion.settings')
#
# Set working directory
# This is required due to src dir mappped to module name `centurion_erp`
# Without this `chdir` code needs to be updated to import from module
# namespace. in addition src dir would also need to be renamed.
os.chdir(path=f'{os.path.dirname(__file__)}/../')

worker = Celery('centurion_erp')

worker.config_from_object(f'django.conf:settings', namespace='CELERY')

worker.autodiscover_tasks()


class DebugTask(CenturionTask):

    def run(self, *args, **kwargs):
        print(f'Debug: args {args}, kwargs {kwargs}')

worker.register_task(task=DebugTask())



@signals.worker_ready.connect( dispatch_uid = 'setup_prometheus' )
def setup_prometheus(**kwargs):

    if not getattr(settings, 'METRICS_ENABLED', False):
        return


    logger.info(f'Setting up prometheus metrics HTTP server on port {str(settings.METRICS_EXPORT_PORT)}.')

    multiproc_folder_path = _setup_multiproc_folder()

    registry = REGISTRY

    logger.info(f'Setting up prometheus metrics directory.')

    multiprocess.MultiProcessCollector(registry, path=multiproc_folder_path)

    logger.info(f'Starting prometheus metrics server.')

    start_http_server( settings.METRICS_EXPORT_PORT, registry=registry)

    logger.info(f'Starting prometheus serving on port {str(settings.METRICS_EXPORT_PORT)}.')



def _setup_multiproc_folder():

    coordination_dir = Path(os.environ["PROMETHEUS_MULTIPROC_DIR"])

    coordination_dir.mkdir(parents=True, exist_ok=True)

    for filepath in coordination_dir.glob("*.db"):

        filepath.unlink()

    return coordination_dir
