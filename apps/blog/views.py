from django.shortcuts import render, get_object_or_404
from .models import Post

def post_list_view(request):
    """
    Renders the blog post list page.
    """
    posts = Post.objects.filter(status='published').order_by('-published_at')
    context = {
        'posts': posts,
    }
    return render(request, 'blog/post_list.html', context)

def post_detail_view(request, slug):
    """
    Renders the blog post detail page.
    """
    post = get_object_or_404(Post, slug=slug, status='published')
    context = {
        'post': post,
    }
    return render(request, 'blog/post_detail.html', context)
