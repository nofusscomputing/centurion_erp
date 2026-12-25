import pytest

from centurion_erp.core.tests.functional.ticket_comment_base.test_functional_ticket_comment_base_serializer import (
    TicketCommentBaseSerializerInheritedCases
)



@pytest.mark.model_ticketcommentsolution
class TicketCommentSolutionSerializerTestCases(
    TicketCommentBaseSerializerInheritedCases
):


    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'Solution comments cant be turned into a thread.' )
    def test_create_thread_immediate_close(self, model_serializer, fake_view,
        api_request_permissions, kwargs_api_create, model_ticketcommentbase,
        kwargs_ticketcommentbase,
    ):
        """ UI/API feature check

        when the user uses field `close_thread=True`, the comment thread must
        close.
        """

        parent_comment = model_ticketcommentbase.objects.create(
            **kwargs_ticketcommentbase()
        )

        parent_comment.is_closed = False
        parent_comment.save()

        kwargs = kwargs_api_create
        kwargs['parent'] = parent_comment.id
        kwargs['ticket'] = parent_comment.ticket.id
        kwargs['close_thread'] = True

        view_set = fake_view(
            user = api_request_permissions['user']['add'],
        )

        view_set.kwargs = {
            'ticket_id': parent_comment.ticket.id,
            'parent_id': parent_comment.id

        }

        serializer = model_serializer['model'](
            context = {
                'request': view_set.request,
                'view': view_set,
            },
            data = kwargs
        )

        serializer.is_valid(raise_exception = True)

        test_object = serializer.save()

        assert test_object.parent.is_closed



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'Solution comments cant be turned into a thread.' )
    def test_reply_existing_thread_close(self, model_serializer, fake_view,
        api_request_permissions, kwargs_api_create, model_ticketcommentbase,
        kwargs_ticketcommentbase,
    ):
        """ UI/API feature check

        when the user uses field `close_thread=True`, the comment thread must
        close.
        """

        parent_comment = model_ticketcommentbase.objects.create(
            **kwargs_ticketcommentbase()
        )

        parent_comment.is_closed = False
        parent_comment.save()


        kwargs = kwargs_ticketcommentbase()
        kwargs['parent'] = parent_comment
        kwargs['ticket'] = parent_comment.ticket

        existing_comment = model_ticketcommentbase.objects.create(
            **kwargs
        )

        kwargs = kwargs_api_create
        kwargs['parent'] = parent_comment.id
        kwargs['ticket'] = parent_comment.ticket.id
        kwargs['close_thread'] = True

        view_set = fake_view(
            user = api_request_permissions['user']['add'],
        )

        view_set.kwargs = {
            'ticket_id': parent_comment.ticket.id,
            'parent_id': parent_comment.id

        }

        serializer = model_serializer['model'](
            context = {
                'request': view_set.request,
                'view': view_set,
            },
            data = kwargs
        )

        serializer.is_valid(raise_exception = True)

        test_object = serializer.save()

        assert test_object.parent.is_closed



    @pytest.mark.regression
    @pytest.mark.xfail( reason = 'Solution comments cant be turned into a thread.' )
    def test_reply_existing_thread_no_close(self, model_serializer, fake_view,
        api_request_permissions, kwargs_api_create, model_ticketcommentbase,
        kwargs_ticketcommentbase,
    ):
        """ UI/API feature check

        when the user uses field `close_thread=True`, the comment thread must
        close.
        """

        parent_comment = model_ticketcommentbase.objects.create(
            **kwargs_ticketcommentbase()
        )

        parent_comment.is_closed = False
        parent_comment.save()


        kwargs = kwargs_ticketcommentbase()
        kwargs['parent'] = parent_comment
        kwargs['ticket'] = parent_comment.ticket

        existing_comment = model_ticketcommentbase.objects.create(
            **kwargs
        )

        kwargs = kwargs_api_create
        kwargs['parent'] = parent_comment.id
        kwargs['ticket'] = parent_comment.ticket.id
        # kwargs['close_thread'] = True

        view_set = fake_view(
            user = api_request_permissions['user']['add'],
        )

        view_set.kwargs = {
            'ticket_id': parent_comment.ticket.id,
            'parent_id': parent_comment.id

        }

        serializer = model_serializer['model'](
            context = {
                'request': view_set.request,
                'view': view_set,
            },
            data = kwargs
        )

        serializer.is_valid(raise_exception = True)

        test_object = serializer.save()

        assert not test_object.parent.is_closed



class TicketCommentSolutionSerializerInheritedCases(
    TicketCommentSolutionSerializerTestCases,
):
    pass


@pytest.mark.module_core
class TicketCommentSolutionSerializerPyTest(
    TicketCommentSolutionSerializerTestCases,
):
    pass
