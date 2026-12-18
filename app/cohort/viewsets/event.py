from api.viewsets.common.tenancy import ReadOnlyModelViewSet

from cohort.models import (
    Event
)

class ViewSet( ReadOnlyModelViewSet ):

    filterset_fields = [
        'host',
        'job',
    ]

    model = Event

    search_fields = [ ]
