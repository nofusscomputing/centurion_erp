---
title: Tasks
description: Tasks administration documentation home for Centurion ERP by No Fuss Computing
date: 2026-12-05
template: project.html
about: https://github.com/nofusscomputing/centurion_erp
---

Centurion ERP does have a background tasks feature. Tasks has the following components:

- Broker

- Task storage

- Workers.


## Broker

We use RabbitMQ as the message broker for the tasks system. To configure it, adjust the following settings.

``` py

CELERY_BROKER_URL = 'amqp://<username>:<password>@<rabbit MQ server address>:5672/itsm'

```


## Task Storage

All tasks as soon as they are created, are stored in the database.


## Workers

We have workers available is part of the docker container build, which can be started as follows:

``` sh

docker run --detach \
    --name centurion-worker \
    --restart always \
    --env 'IS_WORKER=true' \
    --env 'PROMETHEUS_MULTIPROC_DIR=/data/prometheus'
    nofusscomputing/centurion-erp:latest

```

Additionally you can also launch it directly from the cli if you have installed centurion-erp via pip.

``` sh

PROMETHEUS_MULTIPROC_DIR=prometheus celery \
    -A centurion-erp \
    worker \
    -l INFO

```

!!! tip
    To test the tasks system you can run `manage celery_debug` from the centurion-erp container. The command will return success/failure
