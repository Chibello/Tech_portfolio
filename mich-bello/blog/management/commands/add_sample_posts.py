# Step 1: Create categories first
from django.core.management.base import BaseCommand 
from django.contrib.auth.models import User 
from blog.models import Category, Tag, Post 
from django.utils import timezone 
from datetime import datetime, timedelta
from portfolio.blog.models import Category

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Category, Tag, Post
from django.utils import timezone

class Command(BaseCommand):
    help = 'Add sample blog posts'

    def handle(self, *args, **options):
        # Get or create author
        author, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'first_name': 'Admin',
                'last_name': 'User'
            }
        )
        if created:
            author.set_password('admin123')
            author.save()

        # Create categories
        categories_data = [
            {'name': 'Django', 'description': 'Django web framework tutorials and tips'},
            {'name': 'Python', 'description': 'Python programming language articles'},
            {'name': 'Web Development', 'description': 'General web development topics'},
            {'name': 'JavaScript', 'description': 'JavaScript and frontend development'},
            {'name': 'DevOps', 'description': 'Deployment and development operations'},
        ]
        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {category.name}'))

        # Create tags
        tags_data = [
            'django', 'python', 'web-development', 'tutorial', 'beginners',
            'advanced', 'rest-api', 'database', 'deployment', 'docker',
            'aws', 'react', 'vue', 'javascript', 'css', 'html5'
        ]
        tags = {}
        for tag_name in tags_data:
            tag, created = Tag.objects.get_or_create(name=tag_name.title())
            tags[tag_name] = tag
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created tag: {tag.name}'))

        # Create sample posts
        sample_posts = [
            {
                'title': "Getting Started with Django: A Beginner's Guide",
                'excerpt': "Learn the basics of Django web framework and build your first web application from scratch.",
                'content': "Django is a high-level Python web framework...",
                'category': categories['Django'],
                'tags': ['django', 'python', 'web-development']
            },
            {
                'title': "Advanced Python Tips and Tricks",
                'excerpt': "Boost your Python skills with these advanced tips and best practices.",
                'content': "Python is versatile and powerful...",
                'category': categories['Python'],
                'tags': ['python', 'advanced', 'tutorial']
            },
            {
                'title': "Deploying Django Applications with Docker",
                'excerpt': "Learn how to containerize your Django apps using Docker and deploy to production.",
                'content': "Containerization simplifies deployment...",
                'category': categories['DevOps'],
                'tags': ['django', 'docker', 'deployment', 'aws']
            },
        ]

        for post_data in sample_posts:
            post, created = Post.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'author': author,
                    'excerpt': post_data['excerpt'],
                    'content': post_data['content'],
                    'category': post_data['category'],
                    'published_date': timezone.now(),
                }
            )
            if created:
                for tag_name in post_data['tags']:
                    post.tags.add(tags[tag_name])
                post.save()
                self.stdout.write(self.style.SUCCESS(f'Created post: {post.title}'))

categories_data = [
    {'name': 'Django', 'description': 'Django web framework tutorials and tips'},
    {'name': 'Python', 'description': 'Python programming language articles'},
    {'name': 'Web Development', 'description': 'General web development topics'},
    {'name': 'JavaScript', 'description': 'JavaScript and frontend development'},
    {'name': 'DevOps', 'description': 'Deployment and development operations'},
]

categories = {}
for cat_data in categories_data:
    category, created = Category.objects.get_or_create(
        name=cat_data['name'],
        defaults={'description': cat_data['description']}
    )
    categories[cat_data['name']] = category

# Step 2: Create sample posts using the already defined categories
sample_posts = [
    {
        'title': "Getting Started with Django: A Beginner's Guide",
        'excerpt': "Learn the basics of Django web framework and build your first web application from scratch.",
        'content': "Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. In this post, we'll cover installation, creating your first app, and routing URLs.",
        'category': categories['Django'],
        'tags': ['django', 'python', 'web-development']
    },
    {
        'title': "Advanced Python Tips and Tricks",
        'excerpt': "Boost your Python skills with these advanced tips and best practices.",
        'content': "Python is versatile and powerful. In this post, we explore list comprehensions, decorators, context managers, and more.",
        'category': categories['Python'],
        'tags': ['python', 'advanced', 'tutorial']
    },
    {
        'title': "Deploying Django Applications with Docker",
        'excerpt': "Learn how to containerize your Django apps using Docker and deploy to production.",
        'content': "Containerization simplifies deployment. We'll cover Dockerfiles, docker-compose, and deploying to cloud providers.",
        'category': categories['DevOps'],
        'tags': ['django', 'docker', 'deployment', 'aws']
    },
]
