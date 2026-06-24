import uuid

from django.conf import settings
from django.db import models


class Profile(models.Model):
    """Informações adicionais relacionadas ao usuário se necessário."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f'Profile de {self.user.username}'


class CustomToken(models.Model):
    key = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name='auth_token', on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=['user'])]

    def __str__(self) -> str:
        return str(self.key)
