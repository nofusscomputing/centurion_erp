from drf_spectacular.openapi import AutoSchema
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
)


from centurion_erp.api.viewsets.common.tenancy import ReadOnlyModelViewSet

from centurion_erp.cohort.models import (
    Job
)



@extend_schema_view(
    create = extend_schema(exclude = True),
    destroy = extend_schema(exclude = True),
    list = extend_schema(
        summary = 'Fetch all Jobs',
        description='Get all Cohort Jobs from the database.',
    ),
    retrieve = extend_schema(
        summary = 'Fetch a single job',
        description='.',
    ),
    update = extend_schema(exclude = True),
    partial_update = extend_schema(exclude = True),
)
class ViewSet( ReadOnlyModelViewSet, AutoSchema ):

    filterset_fields = []

    model = Job

    search_fields = []
