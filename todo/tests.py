from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import ToDo


class ToDoViewSetTests(APITestCase):
    def setUp(self):
        self.todo = ToDo.objects.create(name='Buy milk')
        self.list_url = reverse('todo-list')
        self.detail_url = reverse('todo-detail', args=[self.todo.pk])

    def test_list(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.json(),
            [{'id': self.todo.pk, 'name': 'Buy milk', 'status_don': False}],
        )

    def test_create(self):
        response = self.client.post(self.list_url, {'name': 'Walk dog'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(ToDo.objects.filter(name='Walk dog', status_don=False).exists())

    def test_create_rejects_name_over_max_length(self):
        response = self.client.post(self.list_url, {'name': 'x' * 11}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.json())

    def test_retrieve(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['name'], 'Buy milk')

    def test_update(self):
        response = self.client.put(
            self.detail_url, {'name': 'Buy eggs', 'status_don': True}, format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.name, 'Buy eggs')
        self.assertTrue(self.todo.status_don)

    def test_partial_update(self):
        response = self.client.patch(self.detail_url, {'status_don': True}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.name, 'Buy milk')
        self.assertTrue(self.todo.status_don)

    def test_delete(self):
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(ToDo.objects.filter(pk=self.todo.pk).exists())
