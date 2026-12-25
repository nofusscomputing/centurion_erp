
import pytest

from centurion_erp.api.tests.functional.viewset.test_functional_tenancy_viewset import (
    SubModelViewSetInheritedCases
)

from centurion_erp.core.viewsets.ticket_comment import (
    ViewSet,
)



@pytest.mark.model_ticketcommentbase
class ViewsetTestCases(
    SubModelViewSetInheritedCases,
):


    @pytest.fixture( scope = 'function' )
    def viewset(self):
        return ViewSet



    def test_function_get_queryset_filtered_results_action_list_user_tenancies_only(self,
        viewset_mock_request, organization_one, organization_two, model
    ):

        viewset = viewset_mock_request

        viewset.action = 'list'

        if not viewset.model:
            pytest.xfail( reason = 'no model exists, assuming viewset is a base/mixin viewset.' )

        only_user_results_returned = True

        queryset = viewset.get_queryset()

        objects = model.objects.all()

        assert len( objects ) >= 2, 'multiple objects must exist for test to work'
        assert len( queryset ) > 0, 'Empty queryset returned. Test not possible'
        if model._meta.model_name != 'tenant':
            assert len(model.objects.filter( organization = organization_one)) > 0, 'objects in user org required for test to work.'
            objects[1].ticket.organization = organization_two
            objects[1].ticket.save()
            objects[1].save()
            assert len(model.objects.filter( organization = organization_two)) > 0, 'objects in different org required for test to work.'


        for result in queryset:

            if result.get_tenant() != organization_one:
                only_user_results_returned = False

        assert only_user_results_returned



    @pytest.fixture( scope = 'function' )
    def mocked_viewset(self, viewset, django_db_blocker,
        api_request_permissions, model, model_kwargs, fake_view,
    ):
        """ Test setup for private ticket comments.
        """


        with django_db_blocker.unblock():

            user = api_request_permissions['user']['view']
            user2 = api_request_permissions['user']['add']
            user3 = api_request_permissions['user']['delete']
            user4 = api_request_permissions['user']['change']

            view_perm = user.groups.first().roles.filter(
                name__contains = 'view'
            ).first().permissions.first()

            user2.groups.first().roles.filter(
                name__contains = 'add'
            ).first().permissions.add(view_perm)

            user3.groups.first().roles.filter(
                name__contains = 'delete'
            ).first().permissions.add(view_perm)

            user4.groups.first().roles.filter(
                name__contains = 'change'
            ).first().permissions.add(view_perm)

            kwargs = model_kwargs()
            kwargs['user'] = user2.get_entity()
            non_private_comment = model.objects.create( **kwargs )

            self.non_private_comment_user = user2

            kwargs = model_kwargs()
            kwargs['ticket'] = non_private_comment.ticket
            kwargs['user'] = user.get_entity()
            kwargs['private'] = True
            private_comment = model.objects.create( **kwargs )

            self.private_comment_user = user


            kwargs = model_kwargs()
            kwargs['ticket'] = non_private_comment.ticket
            kwargs['user'] = user3.get_entity()
            kwargs['private'] = False
            another_non_private_comment = model.objects.create( **kwargs )

            self.another_non_private_comment_user = user3


            kwargs = model_kwargs()
            kwargs['ticket'] = non_private_comment.ticket
            kwargs['user'] = user4.get_entity()
            kwargs['private'] = True
            another_private_comment = model.objects.create( **kwargs )

            self.another_private_comment_user = user4


        fake_viewset = fake_view(
            action = 'list',
            user = user
        )

        viewset = viewset()

        viewset.action = 'list'

        viewset.kwargs = {
            'ticket_id': non_private_comment.ticket.id
        }

        viewset.permissions_required = [
            f'{model._meta.app_label}.view_{model._meta.model_name}'
        ]

        viewset.request = fake_viewset.request


        yield viewset

        del self.non_private_comment_user

        del self.private_comment_user

        del self.another_non_private_comment_user

        del self.another_private_comment_user

        with django_db_blocker.unblock():

            user2.groups.first().roles.filter(
                name__contains = 'add'
            ).first().permissions.remove(
                view_perm
            )

            user3.groups.first().roles.filter(
                name__contains = 'delete'
            ).first().permissions.remove(
                view_perm
            )

            user4.groups.first().roles.filter(
                name__contains = 'change'
            ).first().permissions.remove(
                view_perm
            )


            ticket = non_private_comment.ticket

            non_private_comment.delete()
            private_comment.delete()

            another_non_private_comment.delete()

            another_private_comment.delete()

            ticket.delete()

        del viewset



    def test_function_get_queryset_filtered_results_no_private_comments(self,
        mocked_viewset, viewset, model, model_kwargs
    ):
        """ Private comments check.

        A user that did not create the comment should not see any private comments.
        """

        contains_private_comments = False

        all_comments = model.objects.all()

        assert len(all_comments) == 4, \
            'Test cant continue if both private, non private and other non-private' \
                ' comments dont exist'

        assert len(all_comments.filter(
            user_id = self.non_private_comment_user.get_entity().id,
            private = False
        )) >= 1, \
            'Test cant continue if there is no public comment'

        assert len(all_comments.filter(
            user_id = self.private_comment_user.get_entity().id,
            private = True
        )) >= 1, \
            'Test cant continue if there is no private comment'

        assert len(all_comments.filter(
            user_id = self.another_non_private_comment_user.get_entity().id,
            private = False
        )) >= 1, \
            'Test cant continue if there is not the second public comment'

        assert len(all_comments.filter(
            user_id = self.another_private_comment_user.get_entity().id,
            private = True
        )) >= 1, \
            'Test cant continue if there is no additional private comment'

        viewset = mocked_viewset

        viewset.request.user = self.non_private_comment_user

        queryset = viewset.get_queryset()

        for result in queryset:

            if result.private and result.user.id != viewset.request.user.get_entity().id:
                contains_private_comments = True


        assert not contains_private_comments



    def test_function_get_queryset_filtered_results_private_comment_user(self,
        mocked_viewset, viewset, model, model_kwargs
    ):
        """ Private comments check.

        A user that did create the comment should see their own private comments.
        """

        contains_private_comments = False

        all_comments = model.objects.all()

        assert len(all_comments) == 4, \
            'Test cant continue if both private, non private and other non-private' \
                ' comments dont exist'

        assert len(all_comments.filter(
            user_id = self.non_private_comment_user.get_entity().id,
            private = False
        )) >= 1, \
            'Test cant continue if there is no public comment'

        assert len(all_comments.filter(
            user_id = self.private_comment_user.get_entity().id,
            private = True
        )) >= 1, \
            'Test cant continue if there is no private comment'

        assert len(all_comments.filter(
            user_id = self.another_non_private_comment_user.get_entity().id,
            private = False
        )) >= 1, \
            'Test cant continue if there is not the second public comment'

        assert len(all_comments.filter(
            user_id = self.another_private_comment_user.get_entity().id,
            private = True
        )) >= 1, \
            'Test cant continue if there is no additional private comment'

        viewset = mocked_viewset

        viewset.request.user = self.private_comment_user

        queryset = viewset.get_queryset()

        for result in queryset:

            if result.private and result.user.id != viewset.request.user.get_entity().id:
                contains_private_comments = True


        assert not contains_private_comments



    def test_function_get_queryset_filtered_results_private_comments_allowed_triage_user(self,
        mocked_viewset, viewset, model, model_kwargs
    ):
        """ Private comments check.

        A user with triage permissions should see all comments, including private comments.
        """

        all_comments = model.objects.all()

        assert len(all_comments) == 4, \
            'Test cant continue if both private, non private and other non-private' \
                ' comments dont exist'

        assert len(all_comments.filter(
            user_id = self.non_private_comment_user.get_entity().id,
            private = False
        )) >= 1, \
            'Test cant continue if there is no public comment'

        assert len(all_comments.filter(
            user_id = self.private_comment_user.get_entity().id,
            private = True
        )) >= 1, \
            'Test cant continue if there is no private comment'

        assert len(all_comments.filter(
            user_id = self.another_non_private_comment_user.get_entity().id,
            private = False
        )) >= 1, \
            'Test cant continue if there is not the second public comment'

        assert len(all_comments.filter(
            user_id = self.another_private_comment_user.get_entity().id,
            private = True
        )) >= 1, \
            'Test cant continue if there is no additional private comment'

        viewset = mocked_viewset

        # use the non private comment user and give triage perms. all comments must return
        viewset.request.user = self.non_private_comment_user

        viewset._has_triage = True

        queryset = viewset.get_queryset()


        assert len(queryset) == 4, 'Failed, there should have been four comments that returned'



class TicketCommentBaseViewsetInheritedCases(
    ViewsetTestCases,
):
    pass



@pytest.mark.module_core
class TicketCommentBaseViewsetPyTest(
    ViewsetTestCases,
):


    @pytest.mark.xfail( reason = 'Action comments are excluded as user should not create via api.' )
    def test_function_get_meta_urls_sub_models_keys(self,
        viewset_mock_request, model,
    ):
        """Test function `get_meta_urls`

        Ensure that the `sub_models` keys contain all of the models when the
        model tested is the base_model.
        """


        if model != model()._base_model:
            pytest.xfail( reason = 'model is not a base model, Test is N/A.' )


        urls = viewset_mock_request.get_meta_urls()

        sub_models: list = []

        for sub_model in apps.get_models():

            if issubclass(sub_model, model) and sub_model != model:
                sub_models.append(sub_model)


        assert 'sub_models' in urls, 'Missing sub-models key. test cant continue'


        assert sorted(
            [ key for key, value in urls['sub_models'].items() ]
        ) == sorted(
            [ sub_model._meta.model_name for sub_model in sub_models ]
        )



    @pytest.mark.xfail( reason = 'Action comments are excluded as user should not create via api.' )
    def test_function_get_meta_urls_sub_models_values(self,
        viewset_mock_request, model
    ):
        """Test function `get_meta_urls`

        Ensure that the `sub_models` key values contain the correct url for 
        each of the sub_models.
        """


        if model != model()._base_model:
            pytest.xfail( reason = 'model is not a base model' )

        urls = viewset_mock_request.get_meta_urls()

        sub_models: list = []

        for sub_model in apps.get_models():

            if issubclass(sub_model, model) and sub_model != model:
                sub_models.append(sub_model)


        assert 'sub_models' in urls, 'Missing sub-models key. test cant continue'


        assert sorted(
            [ value['url'] for key, value in urls['sub_models'].items() ]
        ) == sorted(
            [
                sub_model(
                    **viewset_mock_request.kwargs
                ).get_url(many = True) for sub_model in sub_models
            ]
        )

