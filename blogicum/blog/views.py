"""Представления приложения blog."""
from django.shortcuts import get_object_or_404, render
from django.utils.timezone import now

from .constants import POSTS_ON_MAIN_PAGE
from .models import Category, Post


def filter_published_posts(posts):
    """Оставить опубликованные посты с опубликованной категорией."""
    return posts.select_related(
        'category', 'location', 'author'
    ).filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=now()
    )


def index(request):
    """Показать главную страницу с последними публикациями."""
    post_list = filter_published_posts(
        Post.objects.all()
    )[:POSTS_ON_MAIN_PAGE]
    return render(request, 'blog/index.html', {'post_list': post_list})


def post_detail(request, post_id):
    """Показать страницу отдельной публикации."""
    post = get_object_or_404(
        filter_published_posts(Post.objects.all()), pk=post_id
    )
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """Показать страницу категории."""
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True
    )
    post_list = filter_published_posts(category.posts.all())
    return render(
        request,
        'blog/category.html',
        {'category': category, 'post_list': post_list}
    )
