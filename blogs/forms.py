"""ModelForm used for creating and editing BlogPost instances."""

from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Post title'}),
            'text': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Write your post...'}),
        }
