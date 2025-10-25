from django.shortcuts import render
from django.views.generic import ListView, CreateView, DeleteView, UpdateView

from blogpost.forms import blogForm
from .models import BlogPost
from django.urls import reverse_lazy

class BlogView(ListView):
    model = BlogPost
    template_name = 'blogpost/blog_list.html'
    context_object_name = 'posts'

class BlogCreateWithFields(CreateView):
    model = BlogPost
    fields = ['title', 'content', 'author', 'published_date']
    template_name = 'blogpost/blog_form.html'
    success_url = reverse_lazy('BlogPost:blog_list')

class BlogCreateWithForms(CreateView):
    model = BlogPost
    form_class = blogForm
    template_name = 'blogpost/blog_form2.html'
    success_url = reverse_lazy('BlogPost:blog_list')

class BlogDeleteView(DeleteView):
    model = BlogPost
    pk_url_kwarg = 'id'
    template_name = 'blogpost/blog_delete.html'
    success_url = reverse_lazy('BlogPost:blog_list')

class BlogUpdateView(UpdateView):
    model = BlogPost
    fields = ['title', 'content', 'author']
    pk_url_kwarg = 'id'
    template_name = 'blogpost/blog_update.html'
    success_url = reverse_lazy('BlogPost:blog_list')