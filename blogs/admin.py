"""Admin registration for BlogPost."""

from django.contrib import admin

from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    exclude = ('author',)  # always bound to the logged-in admin user
    list_display = ('title', 'author', 'date_added')
    list_filter = ('author', 'date_added')
    search_fields = ('title', 'text')

    def save_model(self, request, obj, form, change):
        # Posts created in the admin are automatically linked to the superuser.
        if obj.author_id is None:
            obj.author = request.user
        super().save_model(request, obj, form, change)
