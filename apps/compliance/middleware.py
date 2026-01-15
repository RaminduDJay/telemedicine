import logging
from apps.compliance.models import AuditLog

class AuditLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.logger = logging.getLogger('compliance')
    
    def __call__(self, request):
        response = self.get_response(request)
        
        # Log API requests to compliance audit trail
        if request.path.startswith('/api/'):
            log_entry = {
                'method': request.method,
                'path': request.path,
                'user': request.user.email if request.user.is_authenticated else 'anonymous',
                'status_code': response.status_code,
                'ip_address': self._get_client_ip(request),
            }
            self.logger.info(f"API Request: {log_entry}")
        
        return response
    
    def _get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')
