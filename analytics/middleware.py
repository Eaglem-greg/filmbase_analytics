from .models import PageView
from user_agents import parse
import logging

logger = logging.getLogger(__name__)

class PageViewMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.session.session_key:
            request.session.save()
        banned_prefix = ('/static/', '/media/', '/admin/', '/analytics/', '/auth/', '/signup/')
        if any(request.path.startswith(prefix) for prefix in banned_prefix):
            return self.get_response(request)
        try:
            user_agent_raw = request.META.get('HTTP_USER_AGENT', '')
            parse_agent = parse(user_agent_raw)
            PageView.objects.create(
            url = request.build_absolute_uri(),
            method_http = request.method,
            user = request.user if request.user.is_authenticated else None,
            session_key = request.session.session_key,
            ip_address = self.get_client_ip(request),
            user_agent = user_agent_raw,
            browser = parse_agent.browser.family,
            os = parse_agent.os.family,
            device = 'mobile' if parse_agent.is_mobile else 'tablet' if parse_agent.is_tablet else 'desktop',
            )
        except Exception as e:
            logger.error(f"Ошибка при сохранении PageView: {e}")

        response = self.get_response(request)
        return response  

    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip