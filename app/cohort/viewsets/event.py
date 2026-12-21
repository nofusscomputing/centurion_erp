from centurion_erp.api.viewsets.common.tenancy import ReadOnlyModelViewSet

from centurion_erp.cohort.models import (
    Event
)

class ViewSet( ReadOnlyModelViewSet ):

    filterset_fields = [
        'host',
        'job',
    ]

    model = Event

    search_fields = [ ]
