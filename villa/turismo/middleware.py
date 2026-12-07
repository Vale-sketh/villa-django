from django.contrib.auth import logout
from django.conf import settings


class AdminSessionBoundaryMiddleware:
    session_key = 'admin_area_active'

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        admin_path = '/admin/'
        static_path = '/' + settings.STATIC_URL.lstrip('/')

        if request.path.startswith(admin_path):
            if request.user.is_authenticated and request.user.is_staff:
                request.session[self.session_key] = True
        elif (
            request.session.get(self.session_key)
            and not request.path.startswith(static_path)
        ):
            logout(request)

        return self.get_response(request)
