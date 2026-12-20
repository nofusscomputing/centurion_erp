import pytest
import random

from rest_framework.permissions import OperandHolder
from rest_framework.reverse import reverse
from rest_framework.test import APIClient

from centurion_erp.api.tests.functional.test_functional_common_viewset import (
    CommonReadOnlyModelViewSetInheritedCases,
)
from centurion_erp.core.viewsets.celery_log import ViewSet



@pytest.mark.model_taskresult
class ViewsetTestCases(
    CommonReadOnlyModelViewSetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet



    @pytest.fixture( scope = 'function' )
    def viewset_mock_request(self, django_db_blocker, viewset,
        clean_model_from_db, api_request_permissions,
        model_user, kwargs_user, organization_one, organization_two,
        model_instance, model_kwargs, model, model_ticketcommentbase,
        settings
    ):

        with django_db_blocker.unblock():

            user = api_request_permissions['user']['view']

            kwargs = kwargs_user()
            kwargs['username'] = 'username.two' + str(
                random.randint(1,99) + random.randint(1,99) + random.randint(1,99) )
            user2 = model_user.objects.create( **kwargs )

            self.user = user

            kwargs = model_kwargs()
            if 'organization' in kwargs:
                kwargs['organization'] = organization_one
            if 'user' in kwargs and not issubclass(model, model_ticketcommentbase):
                kwargs['user'] = user2
            user_tenancy_item = model_instance( kwargs_create = kwargs )

            kwargs = model_kwargs()
            if 'organization' in kwargs:
                kwargs['organization'] = organization_two
            if 'user' in kwargs and not issubclass(model, model_ticketcommentbase):
                kwargs['user'] = user
            other_tenancy_item = model_instance( kwargs_create = kwargs )


        settings.SITE_URL = 'http://testserver'

        client = APIClient()
        client.force_authenticate(user=user)

        url = reverse(
                viewname = 'v2:_api_v2_celery_log-list',
                request = None,
                kwargs = {}
            )


        response = client.get(url)

        view_set = response.renderer_context['view']


        yield view_set

        del view_set.request
        del view_set
        del self.user

        clean_model_from_db(model)
        clean_model_from_db(model_user)



    @pytest.mark.xfail( reason = 'Model is not a tenancy model.' )
    def test_function_get_queryset_filtered_results_action_list_user_tenancies_only(self,
        viewset_mock_request, organization_one, organization_two, model,
        api_request_permissions,
    ):

        viewset = viewset_mock_request

        viewset.action = 'list'

        viewset.allowed_methods = [ 'GET' ]

        # if not viewset.model:
        #     pytest.xfail( reason = 'no model exists, assuming viewset is a base/mixin viewset.' )

        only_user_results_returned = True

        for permission_class in viewset.permission_classes:

            if isinstance(permission_class, OperandHolder):
                permission_class = permission_class.op1_class


            permission_class().has_permission(request = viewset.request, view = viewset)

        queryset = viewset.get_queryset()

        assert len(model.objects.all()) >= 2, 'multiple objects must exist for test to work'
        assert len( queryset ) > 0, 'Empty queryset returned. Test not possible'
        if model._meta.model_name != 'tenant':
            assert len(model.objects.filter( organization = organization_one)) > 0, \
                'objects in user org required for test to work.'
            assert len(model.objects.filter( organization = organization_two)) > 0, \
                'objects in different org required for test to work.'


        for result in queryset:


            if result.get_tenant() not in [
                api_request_permissions['tenancy']['global'],    # Global tenancy
                organization_one
            ]:
                only_user_results_returned = False

        assert only_user_results_returned



class TaskResultViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_core
class TaskResultViewsetPyTest(
    ViewsetTestCases,
):

    pass
