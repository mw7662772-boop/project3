"""Views for the Blog home page and post forms (Exercise 19-1)."""

from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost


def home(request):
    """Display every blog post in chronological order (newest first)."""
    posts = BlogPost.objects.all()
    return render(request, 'blogs/home.html', {'posts': posts})


def new_post(request):
    """Create a new post with a ModelForm."""
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BlogPostForm()
    return render(request, 'blogs/post_form.html', {'form': form, 'action': 'New Post'})


def edit_post(request, pk):
    """Edit an existing post with a ModelForm."""
    post = get_object_or_404(BlogPost, pk=pk)
    if request.method == 'POST':
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BlogPostForm(instance=post)
    return render(
        request,
        'blogs/post_form.html',
        {'form': form, 'action': 'Edit Post', 'post': post},
    )
