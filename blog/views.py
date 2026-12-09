import re
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Post, Category

def post_list(request):
    q = request.GET.get('q', '').strip()
    cat = request.GET.get('cat', '').strip()

    posts_list = Post.objects.all().order_by('-id')

    if cat:
        posts_list = posts_list.filter(category__name=cat)

    if q:
        posts_list = posts_list.filter(title__iregex=r'(?i)' + re.escape(q))

    paginator = Paginator(posts_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    context = {
        'page_title': 'Список публикаций',
        'posts': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'q': q,
        'cat': cat,
    }

    if request.htmx:
        return render(request, 'blog/post_list.html#results', context)

    return render(request, 'blog/post_list.html', context)

def post_detail(request, post_slug):
    post = get_object_or_404(Post, slug=post_slug)
    return render(request, 'blog/post_detail.html', {'post': post})

def post_card_fragment(request, post_slug):
    post = get_object_or_404(Post, slug=post_slug)
    return render(request, 'blog/post_card_include.html', {'post': post})

def about(request):
    return render(request, 'blog/about.html')