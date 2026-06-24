from rest_framework import authentication, exceptions

from .models import CustomToken


class UUIDTokenAuthentication(authentication.BaseAuthentication):
    keyword = 'Token'

    def authenticate(self, request):
        auth = authentication.get_authorization_header(request).split()
        if not auth or auth[0].lower() != self.keyword.lower().encode():
            return None

        if len(auth) != 2:
            raise exceptions.AuthenticationFailed('Token inválido.')

        try:
            token = auth[1].decode()
        except UnicodeError:
            raise exceptions.AuthenticationFailed('Token inválido.')

        return self.authenticate_credentials(token)

    def authenticate_credentials(self, key):
        try:
            token = CustomToken.objects.select_related('user').get(key=key)
        except CustomToken.DoesNotExist:
            raise exceptions.AuthenticationFailed('Token inválido ou expirado.')

        if not token.user.is_active:
            raise exceptions.AuthenticationFailed('Usuário inativo.')

        return (token.user, token)

    def authenticate_header(self, request):
        return self.keyword
