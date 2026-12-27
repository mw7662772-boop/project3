"""Data model for blog posts (Exercise 19-1)."""

from django.db import models


class BlogPost(models.Model):
    """A single blog entry shown on the home page."""

    title = models.CharField(max_length=200)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_added']

    def __str__(self):
        return self.title
