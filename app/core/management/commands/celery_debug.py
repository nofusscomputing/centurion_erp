
from celery.exceptions import TimeoutError
from django.core.management.base import BaseCommand, CommandError
from django_celery_results.models import TaskResult

from centurion import celery_app


class Command(BaseCommand):

    help = "Execute a Celery debug task and retrieve its result."

    def handle(self, *args, **options):
        result = celery_app.send_task(
            "centurion_erp.centurion.celery.DebugTask",
            kwargs={
                "test": True,
                "type": 'management command',
            },
            ignore_result=False,
        )

        self.stdout.write(f"Task ID: {result.id}")

        try:
            result.get(timeout=30, propagate=True)

            task_record = TaskResult.objects.get(
                task_id=result.id
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f"Task completed: {task_record.task_id}"
                )
            )

            self.stdout.write(f"Status: {task_record.status}")
            self.stdout.write(f"Result: {task_record.result}")
            self.stdout.write(f"Worker: {task_record.worker}")
            self.stdout.write(f"Completed: {task_record.date_done}")

            return 0

        except TimeoutError:
            raise CommandError("Celery task timed out.", returncode=1)

        except Exception as exc:
            raise CommandError(
                f"Celery task failed: {exc}",
                returncode=1,
            )
