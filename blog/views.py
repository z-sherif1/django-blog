from django.shortcuts import render, get_object_or_404
from .models import Post, Category
from django.core.paginator import Paginator
# Create your views here.

def post_list(request):
    posts = Post.objects.filter(
        is_published = True
    ).order_by('-created_at')  # - -> descending

    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request,slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    context = {
        'post':post
    }
    return render(request, 'blog/post_detail.html', context)

def category_posts(request, slug):
    category = get_object_or_404(Category, slug = slug )
    posts = Post.objects.filter(
        category= category,
        is_published = True
    ).order_by('-created_at')

    paginator= Paginator(posts, 5)
    page_number= request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category' : category,
        'page_obj' : page_obj
    }
    return render(request , 'blog/post_list.html', context)