from django import forms
from django.contrib.auth import password_validation
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class LoginForm(forms.Form):
    username = forms.CharField(
        label='Nome de usuário',
        max_length=150,
        widget=forms.TextInput(
            attrs={
                'autocomplete': 'username',
                'placeholder': 'Digite seu usuário',
            }
        ),
    )
    password = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(
            attrs={
                'autocomplete': 'current-password',
                'placeholder': 'Digite sua senha',
            }
        ),
    )


class RegisterForm(forms.Form):
    username = forms.CharField(
        label='Nome de usuário',
        max_length=150,
        widget=forms.TextInput(
            attrs={
                'autocomplete': 'username',
                'placeholder': 'Escolha um nome de usuário',
            }
        ),
    )
    password1 = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(
            attrs={
                'autocomplete': 'new-password',
                'placeholder': 'Digite sua senha',
            }
        ),
    )
    password2 = forms.CharField(
        label='Confirme a senha',
        widget=forms.PasswordInput(
            attrs={
                'autocomplete': 'new-password',
                'placeholder': 'Repita sua senha',
            }
        ),
    )

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError('Este nome de usuário já está em uso.')
        return username

    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        password_validation.validate_password(password)
        return password

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise ValidationError('As senhas não coincidem.')
        return cleaned_data
