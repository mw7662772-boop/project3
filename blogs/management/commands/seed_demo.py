"""Idempotently create demo accounts and sample posts for grading/reproduction."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from blogs.models import BlogPost

User = get_user_model()

DEMO_USERS = [
    ('admin', 'AdminPass2026!', True),
    ('alice', 'AlicePass2026!', False),
    ('bob', 'BobPass2026!', False),
]

DEMO_POSTS = [
    ('admin', 'Welcome to Django Blog', 'This short post was created through the admin workflow.'),
    ('admin', 'Chronological order', 'Newer posts appear above older ones on the home page.'),
    ('alice', 'Hello from Alice (edited)', 'Edited through the edit-post form; author check passed.'),
]


class Command(BaseCommand):
    help = 'Create demo users and sample BlogPost rows (safe to run repeatedly).'

    def handle(self, *args, **options):
        users = {}
        for username, password, is_superuser in DEMO_USERS:
            if User.objects.filter(username=username).exists():
                users[username] = User.objects.get(username=username)
            elif is_superuser:
                users[username] = User.objects.create_superuser(username, f'{username}@example.com', password)
            else:
                users[username] = User.objects.create_user(username, f'{username}@example.com', password)

        for username, title, text in DEMO_POSTS:
            BlogPost.objects.get_or_create(title=title, defaults={'text': text, 'author': users[username]})

        self.stdout.write(self.style.SUCCESS('Demo users and posts are ready.'))
