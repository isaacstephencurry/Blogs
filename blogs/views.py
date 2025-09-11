from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404

from .models import Blog_Title, Post
from .forms import Blog_Form, Post_Form

def check_blog_owner(request, blog):
    """Check that the logged-in user is the owner for the requested blog."""
    if blog.owner != request.user:
        raise Http404

def home_page(request):
    """Return the html home page."""
    return render(request, 'blogs/home_page.html')

def blogs(request):
    """Return a page with all the blogs"""
    blogs = Blog_Title.objects.order_by('-date_added')
    user_blogs = []
    community_blogs = []
    for blog in blogs:
        if blog.owner == request.user:
            user_blogs.append(blog)
        else:
            community_blogs.append(blog)

    context = {'user_blogs': user_blogs, 'community_blogs': community_blogs}
    return render(request, 'blogs/blogs.html', context)

def blog(request, blog_id):
    """Return a page with all entries for a specific blog"""
    blog = Blog_Title.objects.get(id=blog_id)
    posts = blog.post_set.order_by('-date_added')
    context = {'blog': blog, 'posts': posts, 'request': request}
    return render(request, 'blogs/blog.html', context)

@login_required
def new_blog(request):
    """Create a new blog"""
    if request.method != 'POST':
        form = Blog_Form()
    else:
        form = Blog_Form(data=request.POST)
        if form.is_valid():
            new_blog = form.save(commit=False)
            new_blog.owner = request.user
            new_blog.save()
            return redirect('blogs:blogs')

    context = {'form': form}
    return render(request, 'blogs/new_blog.html', context)

@login_required
def new_post(request, blog_id):
    """Create a new post"""
    blog = Blog_Title.objects.get(id=blog_id)

    check_blog_owner(request, blog)

    if request.method != 'POST':
        form = Post_Form()
    else:
        form = Post_Form(data=request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.blog = blog
            new_post.save()
            return redirect('blogs:blog', blog_id=blog_id)

    context = {'blog': blog, 'form': form}
    return render(request, 'blogs/new_post.html', context)

@login_required
def edit_post(request, post_id):
    """Edit a post"""
    post = Post.objects.get(id=post_id)
    blog = post.blog

    check_blog_owner(request, blog)

    if request.method != 'POST':
        form = Post_Form(instance=post)
    else:
        form = Post_Form(instance=post, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('blogs:blog', blog_id=blog.id)

    context = {'blog': blog, 'post': post, 'form': form}
    return render(request, 'blogs/edit_post.html', context)