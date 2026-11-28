from rest_framework.throttling import SimpleRateThrottle


class UidRateThrottle(SimpleRateThrottle):
    """120 requisições por minuto por usuário (ou IP), como na API Node."""

    scope = 'uid'

    def get_cache_key(self, request, view):
        identity = getattr(request, 'user', None)
        ident = getattr(identity, 'uid', None) or self.get_ident(request)
        return self.cache_format % {'scope': self.scope, 'ident': ident}
