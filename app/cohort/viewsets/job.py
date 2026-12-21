from centurion_erp.api.viewsets.common.tenancy import ReadOnlyModelViewSet

from centurion_erp.cohort.models import (
    Job
)



class ViewSet( ReadOnlyModelViewSet ):

    filterset_fields = []

    model = Job

    search_fields = []
