#!/bin/sh

set -e

mkdir -p /etc/supervisor/conf.d;
mkdir -p /var/log/nginx;
mkdir -p /var/log/supervisor;

if [ "$1" == "" ]; then


    echo "[Info] Setup SupervisorD"

    if [ ${IS_WORKER} == 'True' ] || [ ${IS_WORKER} == 'true' ]; then

        echo "ENV Var values are WORKER_LOG_LEVEL=${WORKER_LOG_LEVEL:-INFO} and WORKER_QUEUE=${WORKER_QUEUE:-default}";

        CELERY_ARGS="-l ${WORKER_LOG_LEVEL:-INFO} -Q ${WORKER_QUEUE:-default}"

        echo '[info] Creating worker service config';

        cp /etc/supervisor/conf.source/worker.conf /etc/supervisor/conf.d/worker.conf;

        if [ -f '/etc/supervisor/conf.d/worker.conf' ]; then

            echo '[info] Worker service config Created';

        else

            echo '[crit] Worker service config not created';

        fi;

        IS_WORKER='true'


    else

        if [ -d ${CENTURION_STATIC_ROOT} ]; then

            echo '[info] Creating static contents.';

            mkdir -p "${CENTURION_STATIC_ROOT}";

            rm -fr /data/static/*;

            manage collectstatic --no-input;


        fi

        echo '[info] Creating uwsgi service config';

        cp /etc/supervisor/conf.source/uwsgi.conf /etc/supervisor/conf.d/uwsgi.conf;

        if [ -f '/etc/supervisor/conf.d/uwsgi.conf' ]; then

            echo '[info] uwsgi service config Created';

        else

            echo '[crit] uwsgi service config not created';

        fi;


        echo '[info] Creating nginx service config';

        cp /etc/supervisor/conf.source/nginx.conf /etc/supervisor/conf.d/nginx.conf;

        if [ -f '/etc/supervisor/conf.d/nginx.conf' ]; then

            echo '[info] NginX service config Created';

        else

            echo '[crit] NginX service config not created';

        fi;


        echo '[info] Creating nginx service config';

        cp /etc/supervisor/conf.source/cron.conf /etc/supervisor/conf.d/cron.conf;

        if [ -f '/etc/supervisor/conf.d/cron.conf' ]; then


            chmod 744 -R /etc/crontabs;

            chown 0:0 -R /etc/crontabs;


            echo '[info] CronD service config Created';

        else

            echo '[crit] CronD service config not created';

        fi;


        echo "[info] Fetching available feature flags";

        export init_dir=${PWD}
        
        manage feature_flag;

    fi;


    echo "[info] SupervisorD Setup successfully"

    echo "[info] Starting SupervisorCTL";

    if [ ${IS_WORKER} == 'true' ]; then

        echo "Starting Supervisor with CELERY_ARGS=${CELERY_ARGS}";

        CELERY_ARGS="${CELERY_ARGS}" /usr/local/bin/supervisord;

    else

        echo "Starting Supervisor without args.";

        /usr/local/bin/supervisord;

    fi;


else

    exec "$@"

fi
