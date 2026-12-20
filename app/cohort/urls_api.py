from centurion_erp.centurion_feature_flag.urls.routers import DefaultRouter

from centurion_erp.cohort.viewsets import (
    EventViewSet,
    JobViewSet,
)

app_name = "cohort"


router: DefaultRouter = DefaultRouter( trailing_slash = False )


router.register(
    prefix = '/event', viewset = EventViewSet,
    basename = '_api_event'
)
router.register(
    prefix = '/job', viewset = JobViewSet,
    basename = '_api_job'
)


urlpatterns = router.urls
