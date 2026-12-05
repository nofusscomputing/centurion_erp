---
title: Tasks
description: Tasks development documentation home for Centurion ERP by No Fuss Computing
date: 2026-12-04
template: project.html
about: https://github.com/nofusscomputing/centurion_erp
---

We use Celery as the tasks engine within Centurion ERP.


## Requirements

- All tasks must inherit from `centurion.tasks.CenturionTask`.

- when sending a task, do do import, use the task send command.

    ``` py
    from centurion import celery_app

    celery_app.send_task(
        name = "centurion.celery.DebugTask",
        args = (),
        kwargs = {
            "status": "active",
            "limit": 100
        }
    )

    ```

- Tests inherited from:

    - Unit - `centurion.tests.unit.task_centurion.test_unit_task_centurion.CenturionTaskInheritedCases`
