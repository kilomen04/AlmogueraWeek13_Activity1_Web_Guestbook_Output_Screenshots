from django.test import TestCase, Client
from django.urls import reverse
from .models import Entry


class GuestbookTests(TestCase):
    def setUp(self):
        self.url = reverse('guestbook')

    def test_get_shows_unbound_form_with_csrf_token(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['form'].is_bound)
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_post_without_csrf_token_is_forbidden(self):
        client = Client(enforce_csrf_checks=True)
        response = client.post(self.url, {'name': 'A', 'message': 'B'})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(Entry.objects.count(), 0)

    def test_blank_fields_show_errors_and_save_nothing(self):
        for data in ({'name': '', 'message': 'Hi'},
                     {'name': 'Ana', 'message': ''},
                     {'name': '   ', 'message': '   '}):
            response = self.client.post(self.url, data)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'This field is required.')
        self.assertEqual(Entry.objects.count(), 0)

    def test_valid_entry_is_saved_and_displayed(self):
        data = {'name': 'Ana', 'message': 'Hello!'}
        response = self.client.post(self.url, data, follow=True)
        self.assertRedirects(response, self.url)
        self.assertEqual(Entry.objects.count(), 1)
        self.assertContains(response, 'Hello!')
