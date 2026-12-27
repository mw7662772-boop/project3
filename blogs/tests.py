"""Automated checks for Exercises 19-1 and 19-5."""

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import BlogPost

User = get_user_model()


class BlogPostTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser('admin', 'admin@example.com', 'AdminPass2026!')
        self.alice = User.objects.create_user('alice', 'alice@example.com', 'AlicePass2026!')
        self.bob = User.objects.create_user('bob', 'bob@example.com', 'BobPass2026!')
        self.older = BlogPost.objects.create(title='First post', text='Old content', author=self.admin)
        self.newer = BlogPost.objects.create(title='Second post', text='New content', author=self.alice)
        BlogPost.objects.filter(pk=self.older.pk).update(date_added=timezone.now() - timedelta(days=1))

    def test_home_is_public_and_chronological(self):
        self.client.logout()
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        titles = [post.title for post in response.context['posts']]
        self.assertEqual(titles, ['Second post', 'First post'])
        self.assertContains(response, 'by admin')
        self.assertContains(response, 'by alice')

    def test_anonymous_users_cannot_add_or_edit(self):
        for url in (reverse('new_post'), reverse('edit_post', args=[self.older.pk])):
            self.assertEqual(self.client.get(url).status_code, 302)
            self.assertIn('/accounts/login/', self.client.get(url)['Location'])
        self.assertEqual(self.client.post(reverse('new_post'), {'title': 'Hack', 'text': 'x'}).status_code, 302)
        self.assertEqual(self.client.post(
            reverse('edit_post', args=[self.older.pk]), {'title': 'Hack', 'text': 'x'}
        ).status_code, 302)
        self.assertEqual(BlogPost.objects.count(), 2)

    def test_registration_creates_a_usable_account(self):
        response = self.client.post(reverse('register'), {
            'username': 'carol',
            'password1': 'CarolPass2026!',
            'password2': 'CarolPass2026!',
        })
        self.assertRedirects(response, reverse('login'))
        self.assertTrue(self.client.login(username='carol', password='CarolPass2026!'))

    def test_registered_user_can_create_post_and_becomes_author(self):
        self.client.force_login(self.alice)
        response = self.client.post(reverse('new_post'), {
            'title': 'Alice says hello',
            'text': 'This is a brand-new post.',
        })
        self.assertRedirects(response, reverse('home'))
        post = BlogPost.objects.get(title='Alice says hello')
        self.assertEqual(post.author, self.alice)
        self.assertContains(self.client.get(reverse('home')), 'Alice says hello')

    def test_author_can_edit_own_post(self):
        self.client.force_login(self.alice)
        url = reverse('edit_post', args=[self.newer.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        response = self.client.post(url, {'title': 'Edited by Alice', 'text': 'Updated text'})
        self.assertRedirects(response, reverse('home'))
        self.newer.refresh_from_db()
        self.assertEqual(self.newer.title, 'Edited by Alice')
        self.assertEqual(self.newer.text, 'Updated text')

    def test_other_user_cannot_edit_post(self):
        self.client.force_login(self.bob)
        url = reverse('edit_post', args=[self.newer.pk])
        self.assertEqual(self.client.get(url).status_code, 403)
        self.assertEqual(self.client.post(url, {'title': 'Hijacked', 'text': 'bad'}).status_code, 403)
        self.newer.refresh_from_db()
        self.assertEqual(self.newer.title, 'Second post')

    def test_admin_site_creates_post_linked_to_superuser(self):
        self.client.force_login(self.admin)
        response = self.client.post('/admin/blogs/blogpost/add/', {
            'title': 'Admin announcement',
            'text': 'Posted through the Django admin site.',
        })
        self.assertEqual(response.status_code, 302)
        post = BlogPost.objects.get(title='Admin announcement')
        self.assertEqual(post.author, self.admin)
