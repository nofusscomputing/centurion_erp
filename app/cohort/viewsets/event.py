from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
)

from centurion_erp.api.viewsets.common.tenancy import ReadOnlyModelViewSet

from centurion_erp.cohort.models import (
    Event
)



@extend_schema_view(
    create = extend_schema( exclude = True ),
    destroy = extend_schema( exclude = True ),
    list = extend_schema(
        summary = 'Fetch all Cohort job events',
        description='.',
    ),
    retrieve = extend_schema(
        summary = 'Fetch a Cohort job event.',
        description='.',
    ),
    update = extend_schema( exclude = True ),
    partial_update = extend_schema( exclude = True ),
)
class ViewSet( ReadOnlyModelViewSet ):

    filterset_fields = [
        'host',
        'job',
    ]

    model = Event

    search_fields = [ ]
