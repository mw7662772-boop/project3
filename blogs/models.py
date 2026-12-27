"""Data model for blog posts (Exercise 19-1)."""

from django.conf import settings
from django.db import models


class BlogPost(models.Model):
    """A single blog entry shown on the home page, owned by one user."""

    title = models.CharField(max_length=200)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts',
    )

    class Meta:
        ordering = ['-date_added']

    def __str__(self):
        return self.title
