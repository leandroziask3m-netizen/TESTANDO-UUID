from django.contrib.auth.models import User
from django.test import Client, TestCase

from .models import CustomToken


class LoginAPITest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass123')

    def test_api_login_returns_token(self):
        response = self.client.post('/api/token/', {'username': 'testuser', 'password': 'testpass123'}, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('token', response.json())
        token_value = response.json()['token']
        token = CustomToken.objects.get(key=token_value)
        self.assertEqual(token.user, self.user)

    def test_api_login_rejects_invalid_credentials(self):
        response = self.client.post('/api/token/', {'username': 'testuser', 'password': 'wrongpass'}, content_type='application/json')
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json().get('detail'), 'Credenciais inválidas.')


class RegisterAPITest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_api_register_creates_user_and_returns_token(self):
        response = self.client.post(
            '/api/register/',
            {
                'username': 'newuser',
                'password1': 'strongpass123',
                'password2': 'strongpass123',
            },
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201)
        self.assertIn('token', response.json())
        user = User.objects.get(username='newuser')
        token = CustomToken.objects.get(user=user)
        self.assertEqual(str(token.key), response.json()['token'])

    def test_api_register_rejects_duplicate_username(self):
        User.objects.create_user(username='newuser', password='strongpass123')
        response = self.client.post(
            '/api/register/',
            {
                'username': 'newuser',
                'password1': 'anotherpass123',
                'password2': 'anotherpass123',
            },
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('username', response.json())

    def test_api_register_rejects_password_mismatch(self):
        response = self.client.post(
            '/api/register/',
            {
                'username': 'newuser',
                'password1': 'strongpass123',
                'password2': 'wrongpass123',
            },
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('non_field_errors', response.json())
