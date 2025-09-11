"""Defines URL projects for blogs"""

from django.urls import path
from . import views

app_name = 'blogs'
urlpatterns = [
    # The Home Page
    path('',views.home_page, name='home_page'),

    # Show all the blogs
    path('blogs',views.blogs, name='blogs'),

    # The page for a specific blog and it's posts
    path('blog/<int:blog_id>', views.blog, name='blog'),

    # Page to create a new blog
    path('new_blog', views.new_blog, name='new_blog'),

    # Page to create a new post
    path('new_post/<int:blog_id>', views.new_post, name='new_post'),

    # Page to edit a post
    path('edit_post/<int:post_id>', views.edit_post, name='edit_post'),
]