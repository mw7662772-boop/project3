"""Views for the protected Blog (Exercises 19-1 and 19-5).

All posts are publicly readable. Creating and editing posts requires login,
and editing additionally verifies that the current user owns the target post
*before* the form is processed.
"""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost


def home(request):
    """Display every blog post in chronological order (newest first)."""
    posts = BlogPost.objects.select_related('author').all()
    return render(request, 'blogs/home.html', {'posts': posts})


@login_required
def new_post(request):
    """Allow a registered user to create a post owned by them."""
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post published successfully.')
            return redirect('home')
    else:
        form = BlogPostForm()
    return render(request, 'blogs/post_form.html', {'form': form, 'action': 'New Post'})


@login_required
def edit_post(request, pk):
    """Allow only the author to edit an existing post."""
    post = get_object_or_404(BlogPost, pk=pk)

    # Ownership check must happen before any GET/POST form processing.
    if post.author_id != request.user.id:
        return HttpResponseForbidden('You are only allowed to edit your own posts.')

    if request.method == 'POST':
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully.')
            return redirect('home')
    else:
        form = BlogPostForm(instance=post)
    return render(
        request,
        'blogs/post_form.html',
        {'form': form, 'action': 'Edit Post', 'post': post},
    )


def register(request):
    """Allow visitors to create a registered account."""
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created. Please log in.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
