# blog/views.py
from django.shortcuts import render, get_object_or_404
from .models import Category, Post


def _list(request, posts, category=None):
    return render(request, 'blog/post_list.html', {
        'posts': posts.select_related('category'),
        'categories': Category.objects.all(),
        'category': category,
    })


def post_list(request):
    return _list(request, Post.objects.all())


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    return _list(request, category.posts.all(), category)


def post_detail(request, slug):
    post = get_object_or_404(Post.objects.select_related('category'), slug=slug)
    return render(request, 'blog/post_detail.html', {'post': post})
