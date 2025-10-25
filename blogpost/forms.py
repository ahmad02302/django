from django import forms

from .models import BlogPost


class blogForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'content', 'author', 'published_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control',}),
            'content': forms.Textarea(attrs={'class': 'form-control',}),
            'author': forms.Select(attrs={'class': 'form-control',}),
            'published_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            }
        