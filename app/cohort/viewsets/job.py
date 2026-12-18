from api.viewsets.common.tenancy import ReadOnlyModelViewSet

from cohort.models import (
    Job
)



class ViewSet( ReadOnlyModelViewSet ):

    filterset_fields = []

    model = Job

    search_fields = []
