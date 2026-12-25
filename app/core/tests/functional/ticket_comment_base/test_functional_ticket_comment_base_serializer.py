import pytest



@pytest.mark.model_ticketcommentbase
class TicketCommentBaseSerializerTestCases:



    def test_create_thread_immediate_close(self, model_serializer, fake_view,
        api_request_permissions, kwargs_api_create, model_ticketcommentbase,
        kwargs_ticketcommentbase, mocker
    ):
        """ UI/API feature check

        when the user uses field `close_thread=True`, the comment thread must
        close.
        """

        mocker.patch('centurion_erp.access.models.centurion_user.CenturionUser.has_perm', return_value = True)


        parent_comment = model_ticketcommentbase.objects.create(
            **kwargs_ticketcommentbase()
        )

        parent_comment.is_closed = False
        parent_comment.date_closed = None
        parent_comment.save()

        kwargs = kwargs_api_create.copy()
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



    def test_reply_existing_thread_close(self, model_serializer, fake_view,
        api_request_permissions, kwargs_api_create, model_ticketcommentbase,
        kwargs_ticketcommentbase, mocker,
    ):
        """ UI/API feature check

        when the user uses field `close_thread=True`, the comment thread must
        close.
        """

        mocker.patch('centurion_erp.access.models.centurion_user.CenturionUser.has_perm', return_value = True)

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

        parent_comment.is_closed = False
        parent_comment.date_closed = None
        parent_comment.save()

        kwargs = kwargs_api_create.copy()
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



    def test_reply_existing_thread_no_close(self, model_serializer, fake_view,
        api_request_permissions, kwargs_api_create, model_ticketcommentbase,
        kwargs_ticketcommentbase, mocker
    ):
        """ UI/API feature check

        when the user uses field `close_thread=True`, the comment thread must
        close.
        """

        mocker.patch('centurion_erp.access.models.centurion_user.CenturionUser.has_perm', return_value = True)

        parent_comment = model_ticketcommentbase.objects.create(
            **kwargs_ticketcommentbase()
        )

        parent_comment.is_closed = False
        parent_comment.date_closed = None
        parent_comment.save()


        kwargs = kwargs_ticketcommentbase()
        kwargs['parent'] = parent_comment
        kwargs['ticket'] = parent_comment.ticket

        existing_comment = model_ticketcommentbase.objects.create(
            **kwargs
        )

        parent_comment.is_closed = False
        parent_comment.date_closed = None
        parent_comment.save()

        kwargs = kwargs_api_create.copy()
        kwargs['ticket'] = parent_comment.ticket.id

        view_set = fake_view(
            user = api_request_permissions['user']['add'],
        )

        view_set.kwargs = {
            'ticket_id': parent_comment.ticket.id,
            'parent_id': parent_comment.id

        }

        parent_comment.refresh_from_db()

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




class TicketCommentBaseSerializerInheritedCases(
    TicketCommentBaseSerializerTestCases,
):
    pass


@pytest.mark.module_core
class TicketCommentBaseSerializerPyTest(
    TicketCommentBaseSerializerTestCases,
):
    pass
