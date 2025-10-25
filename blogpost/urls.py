from django.urls import path
from .views import BlogCreateWithForms, BlogView, BlogCreateWithFields, BlogDeleteView, BlogUpdateView
app_name = 'BlogPost'
urlpatterns = [path('', BlogView.as_view(), name='blog_list'), 
               path('create/', BlogCreateWithFields.as_view(), name='blog_create'),
               path('create_with_form/', BlogCreateWithForms.as_view(), name='blog_create_with_form'),
               path('delete/<int:id>/', BlogDeleteView.as_view(), name='blog_delete'),
               path('update/<int:id>/', BlogUpdateView.as_view(), name='blog_update'),]
