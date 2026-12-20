
import django

from centurion_erp.settings.models.app_settings import AppSettings

User = django.contrib.auth.get_user_model()



class MockView:

    _has_import = False

    _has_triage = False

    action: str = None

    app_settings: AppSettings = None

    kwargs: dict = {}

    request = None


    def __init__(self, user: User, model = None, action = None):

        app_settings = AppSettings.objects.select_related('global_organization').get(
            owner_organization = None
        )

        if model is not None:

            self.model = model

        if action:
            self.action = action

        self.request = MockRequest( user = user, app_settings = app_settings)



class MockRequest:

    user = None

    def __init__(self, user: User, app_settings):

        self.user = user

        self.app_settings = app_settings
