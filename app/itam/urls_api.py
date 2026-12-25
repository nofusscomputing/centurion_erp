from centurion_erp.centurion_feature_flag.urls.routers import DefaultRouter

from centurion_erp.accounting.viewsets import asset

from centurion_erp.devops.viewsets import (
    software_enable_feature_flag,
)

from centurion_erp.itam.viewsets import (
    index as itam_index_v2,
    device,
    it_asset_connection,
    it_asset_related,
    # inventory,
    operating_system,
    operating_system_version as operating_system_version,
    software,
    software_version,
)

from centurion_erp.itim.viewsets import (
    service_device as service_device_v2,
)


# app_name = "itam"


router: DefaultRouter = DefaultRouter(trailing_slash=False)


router.register(
    prefix = '', viewset = itam_index_v2.Index,
    basename = '_api_v2_itam_home'
)
router.register(
    prefix = '/(?P<model_name>(itamassetbase)+)', viewset = asset.ViewSet,
    basename = '_api_itamassetbase'
)
router.register(
    prefix = '/(?P<model_name>(itamassetbase)+)', viewset = asset.ViewSet,
    basename = '_api_itamassetbase_sub'
)
router.register(
    prefix = '/device', viewset = device.ViewSet,
    basename = '_api_device'
)
router.register(
    prefix = '/(?P<model_name>(itasset|itassetmodel)+)/(?P<model_id>[0-9]+)/(?P<related_model_name>(connections)+)',
    viewset = it_asset_connection.ViewSet,
    basename = '_api_itassetrelationships'
)
router.register(
    prefix = '/device/(?P<device_id>[0-9]+)/service', viewset = service_device_v2.ViewSet,
    basename = '_api_v2_service_device'
)
# router.register(
#     prefix = '/inventory', viewset = inventory.ViewSet,
#     basename = '_api_v2_inventory'
# )
router.register(
    prefix = '/(?P<model_name>(itasset)+)/(?P<model_id>[0-9]+)/(?P<related_model_name>(operating_system)+)',
    viewset = it_asset_related.ViewSet,
    basename = '_api_itassetoperatingsystem'
)
router.register(
    prefix = '/(?P<model_name>(itasset)+)/(?P<model_id>[0-9]+)/(?P<related_model_name>(software)+)',
    viewset = it_asset_related.ViewSet,
    basename = '_api_itassetsoftware'
)
router.register(
    prefix = '/operating_system', viewset = operating_system.ViewSet,
    basename = '_api_operatingsystem'
)
router.register(
    # prefix = '/operating_system/(?P<operating_system_id>[0-9]+)/installs',
    prefix = '/(?P<model_name>(operating_system)+)/(?P<model_id>[0-9]+)/installs',
    viewset = operating_system.ViewSet,
    basename = '_api_v2_operating_system_installs'
)
router.register(
    prefix = '/operating_system/(?P<operating_system_id>[0-9]+)/version',
    viewset = operating_system_version.ViewSet,
    basename = '_api_operatingsystemversion'
)
router.register(
    prefix = '/software', viewset = software.ViewSet,
    basename = '_api_software'
)
router.register(
    prefix = '/(?P<model_name>(software)+)/(?P<model_id>[0-9]+)/installs',
    viewset = software.SoftwareInstallsViewSet,
    basename = '_api_v2_software_installs'
)
router.register(
    prefix = '/software/(?P<software_id>[0-9]+)/version', viewset = software_version.ViewSet,
    basename = '_api_softwareversion'
)
router.register(
    prefix = '/software/(?P<software_id>[0-9]+)/version', viewset = software_version.ViewSet,
    basename = '_api_softwareversions'
)
router.register(
    prefix = '/software/(?P<software_id>[0-9]+)/feature_flag',
    viewset = software_enable_feature_flag.ViewSet,
    basename = '_api_softwareenablefeatureflag'
)


urlpatterns = router.urls
