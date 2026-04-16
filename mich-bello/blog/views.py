from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q, Count
from django.contrib import messages
from django.http import JsonResponse
from .models import Post, Category, Tag, Comment, Subscription
from .forms import CommentForm, SubscriptionForm

def post_list(request):
    posts_list = Post.objects.filter(status='published').select_related('author', 'category').prefetch_related('tags')
    
    # Filter by category
    category_slug = request.GET.get('category')
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        posts_list = posts_list.filter(category=category)
        current_category = category
    else:
        current_category = None
    
    # Filter by tag
    tag_slug = request.GET.get('tag')
    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        posts_list = posts_list.filter(tags=tag)
        current_tag = tag
    else:
        current_tag = None
    
    # Search
    search_query = request.GET.get('search')
    if search_query:
        posts_list = posts_list.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query) |
            Q(excerpt__icontains=search_query) |
            Q(tags__name__icontains=search_query)
        ).distinct()
    
    # Pagination
    paginator = Paginator(posts_list, 6)  # 6 posts per page
    page = request.GET.get('page')
    
    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    
    # Get categories with post counts
    categories = Category.objects.annotate(
        post_count=Count('posts', filter=Q(posts__status='published'))
    ).filter(post_count__gt=0)
    
    # Get popular tags
    popular_tags = Tag.objects.annotate(
        post_count=Count('posts', filter=Q(posts__status='published'))
    ).filter(post_count__gt=0).order_by('-post_count')[:10]
    
    # Featured posts
    featured_posts = Post.objects.filter(status='published', featured=True).order_by('-publish_date')[:3]
    
    context = {
        'posts': posts,
        'categories': categories,
        'popular_tags': popular_tags,
        'featured_posts': featured_posts,
        'current_category': current_category,
        'current_tag': current_tag,
        'search_query': search_query,
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, year, month, day, slug):
    post = get_object_or_404(
        Post,
        publish_date__year=year,
        publish_date__month=month,
        publish_date__day=day,
        slug=slug,
        status='published'
    )
    
    # Get related posts (same category, excluding current post)
    related_posts = Post.objects.filter(
        category=post.category,
        status='published'
    ).exclude(id=post.id).order_by('-publish_date')[:3]
    
    # Get comments for this post
    comments = post.comments.filter(approved=True)
    
    # Comment form
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
            messages.success(request, 'Your comment has been submitted and is awaiting approval.')
            return redirect(post.get_absolute_url())
    else:
        comment_form = CommentForm()
    
    # Increment view count (you can add a view_count field to Post model if needed)
    
    context = {
        'post': post,
        'related_posts': related_posts,
        'comments': comments,
        'comment_form': comment_form,
    }
    return render(request, 'blog/post_detail.html', context)

def category_list(request):
    categories = Category.objects.annotate(
        post_count=Count('posts', filter=Q(posts__status='published'))
    ).filter(post_count__gt=0).order_by('name')
    
    context = {
        'categories': categories,
    }
    return render(request, 'blog/category_list.html', context)

def tag_list(request):
    tags = Tag.objects.annotate(
        post_count=Count('posts', filter=Q(posts__status='published'))
    ).filter(post_count__gt=0).order_by('name')
    
    context = {
        'tags': tags,
    }
    return render(request, 'blog/tag_list.html', context)

def subscribe(request):
    if request.method == 'POST':
        form = SubscriptionForm(request.POST)
        if form.is_valid():
            subscription, created = Subscription.objects.get_or_create(
                email=form.cleaned_data['email'],
                defaults={'is_active': True}
            )
            if created:
                messages.success(request, 'Thank you for subscribing to our newsletter!')
            else:
                if subscription.is_active:
                    messages.info(request, 'You are already subscribed to our newsletter.')
                else:
                    subscription.is_active = True
                    subscription.save()
                    messages.success(request, 'Welcome back! You have been resubscribed.')
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Subscription successful!'})
            return redirect('blog:post_list')
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'errors': form.errors})
    
    return redirect('blog:post_list')
