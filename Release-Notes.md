## Version 1.40.1

- Immediate release required to fix missing Centurion Templates. The missing templates effected the login template from showing.


## Version 1.40.0

- Updated development environment. Only effects those whom develop Centurion. Of particular note, the commands have changed for launching and "manage" command.

- Added new module **Cohort**. Cohort module will remain behind feature-flag 2026-00045 until it is production ready.


## Version v1.39.0

- Tasks System refactored to bring it into production readiness. This included adding tests to the system to ensure continued functioning.


## Version v1.38.0

- Projects can now have sub-projects.


## Version v1.37.0

- Removed feature flag `2025-00004` enabling usage of accounting module.

- New model `itam.ITAssetModel` that replaces `itam.DeviceModel`. All data from old table to new table occurs during migration admin command.

    As part of migrations the following will occur:

    - Migrate devices table to new itasset table.

    - Search ticket comments for usage of `$device-<original pk>` and update it to `$itasset-<new pk>`

    - Search KB articles for usage of `$device-<original pk>` and update it to `$itasset-<new pk>`

    - Search **all** models with field `model_notes` for usage of `$device-<original pk>` and update it to `$itasset-<new pk>`

    Additionally, now to reference devices (`$device-`), you'll use `$itasset-`. This is the same for device models (`$device_model`), you'll use `$itasset_mdoel-`.

- Model `itam.DeviceSoftware` depreciated in favour of `itam.ITAssetSoftware`

- Endpoint for model `itam.DeviceSoftware` removed.

- Model `itam.DeviceOperatingSystem` depreciated in favour of `itam.ITAssetOperatingSystem`

- Endpoint for model `itam.DeviceOperatingSystem` removed.

- Added ability to be able to build IT Assets via parent <> child relationships.


## Version v1.36.0

This release is an OOB release to address vulnerability see [GHSA-93rj-7648-533c](https://github.com/nofusscomputing/centurion_erp/security/advisories/GHSA-93rj-7648-533c).

- When creating or updating a model, a permission check is now conducted on all foreign key fields to ensure that only a user with permissions to that object can link that object ([GHSA-93rj-7648-533c](https://github.com/nofusscomputing/centurion_erp/security/advisories/GHSA-93rj-7648-533c)).

- Removed changing tenancy to parent groups tenancy from config_management.Groups model.


## Version v1.35.0

- Removed all ingress code paths for depreciated ticket models. This has been done so as to ensure that Centurion ERP has no access to the depreciated models. The models have been kept even though they are depreciated (i.e. no data has been removed). This is due to us not planning to write migrations from the old to new ticket models. If you were one of the few that actually used the old ticket models, please file a ticket notating that you used the old models and that they need to be migrated to the "new" ticket models.

!!! note
    Even though we are offering to write migrations from the old to the new ticket models, understand that unless you have significantly used the old models ( i.e. > 100 tickets) We wont be writing migrations. Additionally this will be weighed against the amount of users whom used the depreciated models. i.e. if enough users used the old models, then we would consider writing migrations. Why? time.

## Version v1.34.0

- Basic logging added to the tenancy permissions


## Version v1.33.0

- remove feature flag `2025-00006`.

- place model Request Ticket behind feature flag `2026-00012` until model ready for production use.

- Support added whe updating role permissions to use format `<app>.<permission>_<model>`

- This release is the first release that provides the routes to [Centurion UI](https://nofusscomputing.com/projects/centurion_user_interface/describing/#ui-routes). As such [Centurion UI v0.14.0](https://github.com/nofusscomputing/centurion_ui/pull/243) will be required for Centurion ERP to work.


## Version v1.32.0

- New Models

    Action comment has been split up into types so as to provide permission control per action comment type and for ease of extensibility. New models are:

    - Ticket Dependency Action Comment

    - Ticket Field Edit Action Comment

    - Ticket Link Model Action Comment

    **Note:** These models are locked behind feature flag `2025-00006` and will remain so until Ticketing is ready for production usage.


## Version v1.31.1

- Correct the x-Forwarded-Proto header

- Correct missing python process metrics.


## Version v1.31.0

- Switch from Gunicorn to uWSGI as the WSGI server.


## Version v1.30.0

- Audit History now captures fields that are related to the model being edited.

- Refactored Metadata to support using [Centurion UI](https://github.com/nofusscomputing/centurion_erp_ui) v0.9.0+


## Version v1.29.0

- New models:

    Any model behind a feature flag will remain behind the flag until production ready.

    - Change Ticket model added behind feature flag `2025-00009`.

    - Incident Ticket model added behind feature flag `2025-00010`.

    - Problem Ticket model added behind feature flag `2025-00011`.

    - Ticket Task model added behind feature flag `2025-00006` and will remain until production ready.

- Removed Models:

    - [see v1.19.0] Removed Depreciated "model History" models

    - [see v1.19.0] Removed Depreciated "model Notes" models

- Markdown Serializer field now provides render data for UI


## Version v1.28.1

- Permissions loader to capture errors gracefully.

- Remove build artifacts from docker container layers


## Version v1.28.0

- No new features. This release added publishing Centurion ERP to https://pypi.org/project/centurion-erp


## Version v1.27.0

- Model [Company](https://nofusscomputing.com/projects/centurion_erp/user/access/company/) now available, as feature flag `2025-00008` has been removed from Centurion ERPs feature flag checks.

- Migration signal added to migrate each manufacturer to a company. This migration will only run once for each manufacturer.


## Verrsion 1.26.0

- Model [Employee](https://nofusscomputing.com/projects/centurion_erp/user/human_resources/employee/) now available, as feature flag `2025-00005` has been removed from Centurion ERPs feature flag checks.

- Migration signal added to create an Employee for each user. This migration will only run once for each user.


## Verrsion 1.25.0

- Centurion ERP relicenced to AGPL-3.0-only

- No end-user noticable features in this release. All new functionality is related to upcoming features.


## Version 1.24.1

- Fixed excessive query response times

## Version 1.24.0

- This release offered no and user feature, just middleware to enable optional tracing of Centurion Code for Administrators.

## Version 1.23.0

- Model Entity now available, as feature flag `2025-00002` has been removed from Centurion ERPs feature flag checks. The assosciated end user feature is [Contact Directory](https://nofusscomputing.com/projects/centurion_erp/user/access/contact/).


## Version 1.22.0

This release is an out of band release targeting the audit in [#980](https://github.com/nofusscomputing/centurion_erp/issues/980)


## Version 1.21.0

- Model [Roles](https://nofusscomputing.com/projects/centurion_erp/user/access/role/) now available, as feature flag `2025-00003` has been removed from Centurion ERPs feature flag checks.

- Model Teams **Removed**

    TL;DR
    _Teams were moved to roles so as to give the same authorization as was assigned under the teams based authorization._

    Teams moved to roles. As part of the migration, Each Teams permissions were moved to a role using the same name as the team the permissions came from. Notes from an team that contained them were also moved to the role. Users assigned to teams were added to a group that shares the name of the team and prefixed with `migrated-team-`. The group was also assigned to the role of the same name.

    !!! danger
        You are advised to conduct a thorough audit of the roles and groups to ensure they only provide the authorization that you intend to have assigned. Care was taking during development of the migration to assist with this, it may still be possible that the migration of authorization from teams to roles has made an error.


## Version 1.20.0

- New User model added.

    New model adds no end user features. Its intent is to consolidate the custom tenancy authorization for Centurion.


## Version 1.19.0

- Added new model for History

    !!! info
        Migration of the old history tables to the new history tables occurs as part of post migration. As such the time it will take to migrate the history is dependent upon how many history entries per model. This should be planned for when upgrading to this version. if for some reason the migration is interrupted, you can safely restart it again by running the migrate command.

    !!! note
        Permission migration from the old history models to the new Audit History models are not migrated. As such users whom used to be able to access history models will need to be granted the required permission to view the new Audit History models

- Added new model for notes

    !!! info
        Migration of the old notes tables to the new note tables occurs as part of post migration. As such the time it will take to migrate the history is dependent upon how many history entries per model. This should be planned for when upgrading to this version. if for some reason the migration is interrupted, you can safely restart it again by running the migrate command.

    !!! note
        Permission migration from the old history models to the new Centurion Notes models are not migrated. As such users whom used to be able to access notes models will need to be granted the required permission to view the new Centurion Notes models

- Removed Django UI

    [UI](https://github.com/nofusscomputing/centurion_erp_ui) must be deployed seperatly.

- Removed API v1


## Version 1.17.0

- Added setting for log files.

    Enables user to specify a default path for centurion's logging. Add the following to your settings file `/etc/itsm/settings.py`

    ``` py
    LOG_FILES = {
        "centurion": "/var/log/centurion.log",    # Normal Centurion Operations
        "weblog": "/var/log/weblog.log",          # All web requests made to Centurion
        "rest_api": "/var/log/rest_api.log",      # Rest API
        "catch_all":"/var/log/catch-all.log"      # A catch all log. Note: does not log anything that has already been logged.
    }

    ```

    With this new setting, the previous setting `LOGGING` will no longer function.

- Renamed `Organization` model to `Tenant` so as to reflect what is actually is.

- `robots.txt` file now being served from the API container at path `/robots.txt` with `User-agent: *` and `Disallow: /`


## Version 1.16.0

- Employees model added behind feature flag `2025-00002` and will remain behind this flag until production ready.

- Ticket and Ticket Comment added behind feature flag `2025-00006` and will remain behind this flag until production ready.

- In preparation of the [Ticket and Ticket Comment model re-write](https://github.com/nofusscomputing/centurion_erp/issues/564)

    - Depreciated Change Ticket

    - Depreciated Ticket Comment Endpoint

    - Depreciated Request Ticket

    - Depreciated Incident Ticket

    - Depreciated Problem Ticket

    - Depreciated Project Task Ticket

    These endpoints still work and will remain so until the new Ticket and Ticket Comment Models are production ready.


## Version 1.15.0

- Entities model added behind feature flag `2025-00002` and will remain behind this flag until production ready.

- Roles model added behind feature flag `2025-00003` and will remain behind this flag until production ready.

- Accounting Module added behind feature flag `2025-00004` and will remain behind this flag until production ready.


## Version 1.14.0

- Git Repository and Git Group Models added behind feature flag `2025-00001`. They will remain behind this feature flag until the Git features are fully developed and ready for use.


## Version 1.13.0

- DevOps Module added.

- Feature Flagging Component added as par of the DevOps module.


## Version 1.11.0

**Note:** Migrations should be performed offline. **Failing to perform** an online migration, the option provided below will not be available if the migration crashes. Running the below commands to reset the database for the migrations to re-run will cause data loss if users are making changes to Centurion.

- History views removed from original Centurion interface.

- History views removed from API v1.

- A migration exists that will move the history from the old tables to the new ones.

    if for some reason the migration crashes enter the following commands in the dbshell `python manage.py dbshell` and restart the migrations

    ``` sql

    delete from access_organization_history;
    delete from access_team_history;

    delete from assistance_knowledge_base_history;
    delete from assistance_knowledge_base_category_history;

    delete from config_management_configgroups_history;
    delete from config_management_configgroupsoftware_history;
    delete from config_management_configgrouphosts_history;

    delete from core_manufacturer_history;
    delete from core_ticketcategory_history;
    delete from core_ticketcommentcategory_history;
    
    delete from itam_device_history;
    delete from itam_devicemodel_history;
    delete from itam_devicetype_history;
    delete from itam_deviceoperatingsystem_history;
    delete from itam_devicesoftware_history;
    delete from itam_operatingsystem_history;
    delete from itam_operatingsystemversion_history;
    delete from itam_software_history;
    delete from itam_softwareversion_history;
    delete from itam_softwarecategory_history;

    delete from itim_cluster_history;
    delete from itim_clustertype_history;
    delete from itim_port_history;
    delete from itim_service_history;

    delete from project_management_project_history;
    delete from project_management_projectmilestone_history;
    delete from project_management_projectstate_history;
    delete from project_management_projecttype_history;
    delete from settings_externallink_history;

    delete from core_model_history;

    ```

    The above commands truncate the data from the new history tables so the migration can run again.


## Version 1.10.0

- Nothing significant to report


## Version 1.9.0

- Nothing significant to report


## Version 1.8.0

- Prometheus exporter added. To enable metrics for the database you will have to update the database backend. see the [docs](https://nofusscomputing.com/projects/centurion_erp/administration/monitoring/#django-exporter-setup) for further information.


## Version 1.5.0

- When v1.4.0 was release the migrations were not merged. As part of the work conducted on this release the v1.4 migrations have been squashed. This should not have any effect on any system that when they updated to v1.4, they ran the migrations and they **completed successfully**. Upgrading from <1.4.0 to this release should also have no difficulties as the migrations required still exist. There are less of them, however with more work per migration.

!!! Note
    If you require the previously squashed migrations for what ever reason. Clone the repo and go to commit 17f47040d6737905a1769eee5c45d9d15339fdbf, which is the commit prior to the squashing which is commit ca2da06d2cd393cabb7e172ad47dfb2dd922d952.


## Version 1.4.0

API redesign in preparation for moving the UI out of centurion to it's [own project](https://github.com/nofusscomputing/centurion_erp_ui). This release introduces a **Feature freeze** to the current UI. Only bug fixes will be done for the current UI.
API v2 is a beta release and is subject to change. On completion of the new UI, API v2 will more likely than not be set as stable.

- A large emphasis is being placed upon API stability. This is being achieved by ensuring the following:

    - Actions can only be carried out by users whom have the correct permissions

    - fields are of the correct type and visible when required as part of the API response

    - Data validations work and notify the user of any issue

    We are make the above possible by ensuring a more stringent test policy.

- New API will be at path `api/v2`.

- API v1 is now **Feature frozen** with only bug fixes being completed. It's recommended that you move to and start using API v2 as this has feature parity with API v1.

- API v1 is **depreciated**

- Depreciation of **ALL** API urls. API v1 Will be [removed in v2.0.0](https://github.com/nofusscomputing/centurion_erp/issues/343) release of Centurion.


# Version 1.3.0

!!! danger "Security"
    As is currently the recommended method of deployment, the Centurion Container must be deployed behind a reverse proxy the conducts the SSL termination.

This release updates the docker container to be a production setup for deployment of Centurion. Prior to this version Centurion ERP was using a development setup for the webserver.

- Docker now uses SupervisorD for container

- Gunicorn WSGI setup for Centurion with NginX as the webserver.

- Container now has a health check.

- To setup container as "Worker", set `IS_WORKER='True'` environmental variable within container. _**Note:** You can still use command `celery -A app worker -l INFO`, although **not** recommended as the container health check will not be functioning_


## Version 1.0.0


Initial Release of Centurion ERP.


### Breaking changes

- Nil
