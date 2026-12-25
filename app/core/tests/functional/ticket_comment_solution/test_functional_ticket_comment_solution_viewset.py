
import pytest
import random

from centurion_erp.api.tests.functional.test_functional_common_viewset import (
    MockRequest
)

from centurion_erp.core.tests.functional.ticket_comment_base.test_functional_ticket_comment_base_viewset import (
    TicketCommentBaseViewsetInheritedCases
)



@pytest.mark.model_ticketcommentsolution
class ViewsetTestCases(
    TicketCommentBaseViewsetInheritedCases,
):


    def test_function_get_queryset_filtered_results_action_list_user_tenancies_only(self, mocker,
        viewset_mock_request, organization_one, organization_two, model
    ):

        viewset = viewset_mock_request

        viewset.action = 'list'
        viewset.permissions_required = [    # Perms check not done, so populate
            f'{model._meta.app_label}.view_{model._meta.model_name}'
        ]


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
            objects[1].ticket.status = objects[1].ticket.TicketStatus.NEW
            objects[1].ticket.is_solved = False
            objects[1].ticket.is_closed = False
            objects[1].ticket.save()
            objects[1].save()

            assert len(model.objects.filter( organization = organization_two)) > 0, 'objects in different org required for test to work.'


        for result in queryset:

            if result.get_tenant() != organization_one:
                only_user_results_returned = False

        assert only_user_results_returned



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'Solution comments are not meant to be marked private' )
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



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'Solution comments are not meant to be marked private' )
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



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'Solution comments are not meant to be marked private' )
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



class TicketCommentSolutionViewsetInheritedCases(
    ViewsetTestCases,
):
    pass


@pytest.mark.module_core
class TicketCommentSolutionViewsetPyTest(
    ViewsetTestCases,
):

    pass
