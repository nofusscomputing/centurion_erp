from centurion_erp.centurion_feature_flag.urls.routers import DefaultRouter

from centurion_erp.itim.viewsets import (
    index as itim_v2,
    cluster as cluster_v2,
    service as service,
    service_cluster,
)



# app_name = "itim"


router: DefaultRouter = DefaultRouter(trailing_slash=False)


router.register(
    prefix = '', viewset = itim_v2.Index,
    basename = '_api_v2_itim_home'
)
router.register(
    prefix = '/cluster', viewset = cluster_v2.ViewSet,
    basename = '_api_cluster'
)
router.register(
    prefix = '/cluster/(?P<cluster_id>[0-9]+)/service', viewset = service_cluster.ViewSet,
    basename = '_api_v2_service_cluster'
)
router.register(
    prefix = '/service', viewset = service.ViewSet,
    basename = '_api_service'
)


urlpatterns = router.urls
