import re
from django.db.models import Q, F, Count
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Post, Category


def post_list(request):
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()

    SEARCH_FIELDS = ("title", "description", "text")
    raw_in = request.GET.getlist("in")
    search_in = [field for field in raw_in if field in SEARCH_FIELDS]
    if not search_in:
        search_in = list(SEARCH_FIELDS)

    posts = Post.objects.filter(status=Post.Status.PUBLISHED).order_by("-id")

    if cat:
        posts = posts.filter(category__name=cat)

    if q:
        pattern = re.escape(q)
        q_filter = Q()
        if "title" in search_in:
            q_filter |= Q(title__iregex=pattern)
        if "description" in search_in:
            q_filter |= Q(description__iregex=pattern)
        if "text" in search_in:
            q_filter |= Q(text__iregex=pattern)
        posts = posts.filter(q_filter)

    paginator = Paginator(posts, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.annotate(
        posts_count=Count("posts", filter=Q(posts__status=Post.Status.PUBLISHED))
    )

    context = {
        "page_title": "Список публикаций",
        "posts": page_obj,
        "page_obj": page_obj,
        "categories": categories,
        "q": q,
        "cat": cat,
        "search_in": search_in,
    }

    if request.htmx:
        return render(request, "blog/post_list.html#results", context)

    return render(request, "blog/post_list.html", context)

def post_detail(request, post_slug):
    post = get_object_or_404(Post, slug=post_slug)

    Post.objects.filter(pk=post.pk).update(views=F("views") + 1)
    post.refresh_from_db(fields=["views"])

    return render(request, "blog/post_detail.html", {"post": post})

def post_card_fragment(request, post_slug):
    post = get_object_or_404(Post, slug=post_slug)
    return render(request, "blog/post_card_include.html", {"post": post})

def about(request):
    return render(request, "blog/about.html")
