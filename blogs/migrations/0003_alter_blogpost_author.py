"""Assign any legacy anonymous posts to a superuser, then require an author."""

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


def assign_orphaned_posts(apps, schema_editor):
    BlogPost = apps.get_model('blogs', 'BlogPost')
    User = apps.get_model(settings.AUTH_USER_MODEL)
    fallback = User.objects.filter(is_superuser=True).order_by('pk').first()
    if fallback is not None:
        BlogPost.objects.filter(author__isnull=True).update(author=fallback)


class Migration(migrations.Migration):
    dependencies = [
        ('blogs', '0002_blogpost_author'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(assign_orphaned_posts, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='blogpost',
            name='author',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='posts',
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
