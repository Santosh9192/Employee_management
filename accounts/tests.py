from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status

class RegistrationTest(APITestCase):
    def test_successful_registration(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'Testpass123',
            'password2': 'Testpass123',
            'first_name': 'John',
            'last_name': 'Doe'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)

    def test_duplicate_email_rejection(self):
        self.client.post('/api/auth/register/', {
            'username': 'testuser2',
            'email': 'test@example.com',
            'password': 'Testpass123',
            'password2': 'Testpass123',
        })
        response = self.client.post('/api/auth/register/', {
            'username': 'testuser3',
            'email': 'test@example.com',
            'password': 'Testpass123',
            'password2': 'Testpass123',
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

class LoginTest(APITestCase):
    def test_successful_login(self):
        User.objects.create_user(username='loginuser', email='login@example.com', password='testpass')
        response = self.client.post('/api/auth/login/', {
            'username': 'loginuser',
            'password': 'testpass'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)

    def test_invalid_credentials(self):
        response = self.client.post('/api/auth/login/', {
            'username': 'nonexistent',
            'password': 'wrongpass'
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)