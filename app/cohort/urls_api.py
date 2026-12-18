from centurion_feature_flag.urls.routers import DefaultRouter

from cohort.viewsets import (
    EventViewSet,
)

app_name = "cohort"


router: DefaultRouter = DefaultRouter( trailing_slash = False )


router.register(
    prefix = '/event', viewset = EventViewSet,
    basename = '_api_event'
)


urlpatterns = router.urls
