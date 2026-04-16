from django.core.management.base import BaseCommand
from portfolioo.models import Project, Profile
from django.utils import timezone
from datetime import datetime, timedelta

class Command(BaseCommand):
    help = 'Add sample projects to the portfolio'

    def handle(self, *args, **options):
        # Create sample projects
        sample_projects = [
            {
                'title': 'E-Commerce Platform',
                'description': 'A full-featured e-commerce platform with user authentication, product management, shopping cart, and payment integration.',
                'detailed_description': 'This e-commerce platform was built using Django and React. It features a responsive design, secure user authentication, product catalog with search and filtering, shopping cart functionality, and Stripe payment integration. The admin panel allows for easy product and order management.',
                'technologies': 'Django React PostgreSQL Redis Stripe AWS Docker',
                'project_type': 'web',
                'project_url': 'https://example-ecommerce.com',
                'github_url': 'https://github.com/username/ecommerce-platform',
                'featured': True,
                'start_date': datetime(2024, 1, 1),
                'end_date': datetime(2024, 3, 15),
            },
            {
                'title': 'Task Management App',
                'description': 'A collaborative task management application with real-time updates, team collaboration, and project tracking.',
                'detailed_description': 'This task management application allows teams to collaborate on projects in real-time. Features include task assignment, due date tracking, file attachments, comments, and real-time notifications. Built with Django Channels for WebSocket support.',
                'technologies': 'Django Channels JavaScript PostgreSQL WebSocket Celery',
                'project_type': 'web',
                'project_url': 'https://taskmanager.example.com',
                'github_url': 'https://github.com/username/task-manager',
                'featured': True,
                'start_date': datetime(2023, 10, 1),
                'end_date': datetime(2023, 12, 20),
            },
            {
                'title': 'Weather Forecast Mobile App',
                'description': 'A cross-platform mobile application for weather forecasting with location-based services and beautiful UI.',
                'detailed_description': 'This mobile app provides accurate weather forecasts with a beautiful, intuitive interface. Features include current weather conditions, 7-day forecasts, location-based services, weather maps, and push notifications for severe weather alerts.',
                'technologies': 'React-Native Node.js MongoDB Express.js OpenWeather-API',
                'project_type': 'mobile',
                'project_url': 'https://play.google.com/store/apps/details?id=com.weatherapp',
                'github_url': 'https://github.com/username/weather-app',
                'featured': False,
                'start_date': datetime(2023, 8, 1),
                'end_date': datetime(2023, 11, 15),
            },
            {
                'title': 'Data Analysis Dashboard',
                'description': 'An interactive dashboard for data visualization and analysis with real-time data processing.',
                'detailed_description': 'This data analysis dashboard processes large datasets and presents them through interactive visualizations. It includes features like real-time data updates, custom report generation, data export functionality, and user access controls.',
                'technologies': 'Python Django Pandas D3.js Chart.js PostgreSQL',
                'project_type': 'data',
                'project_url': 'https://dashboard.example.com',
                'github_url': 'https://github.com/username/data-dashboard',
                'featured': True,
                'start_date': datetime(2024, 2, 1),
                'end_date': None,  # Ongoing project
            },
            {
                'title': 'Social Media API',
                'description': 'A RESTful API for a social media platform with user profiles, posts, comments, and likes.',
                'detailed_description': 'This RESTful API powers a social media platform with comprehensive features including user authentication, post creation, commenting system, like functionality, follower relationships, and real-time notifications. Built with Django REST Framework.',
                'technologies': 'Django Django-REST-Framework JWT PostgreSQL Redis Celery',
                'project_type': 'web',
                'project_url': 'https://api.socialapp.example.com',
                'github_url': 'https://github.com/username/social-media-api',
                'featured': False,
                'start_date': datetime(2023, 9, 1),
                'end_date': datetime(2023, 12, 1),
            },
            {
                'title': 'Machine Learning Fraud Detection',
                'description': 'A machine learning system for detecting fraudulent transactions in real-time.',
                'detailed_description': 'This project implements a machine learning pipeline for detecting fraudulent financial transactions. It includes data preprocessing, feature engineering, model training with various algorithms, and a real-time prediction API. The system achieves 95% accuracy in fraud detection.',
                'technologies': 'Python Scikit-learn Pandas NumPy FastAPI Docker',
                'project_type': 'data',
                'project_url': '',
                'github_url': 'https://github.com/username/fraud-detection',
                'featured': True,
                'start_date': datetime(2024, 1, 15),
                'end_date': datetime(2024, 4, 1),
            },
        ]

        for project_data in sample_projects:
            project, created = Project.objects.get_or_create(
                title=project_data['title'],
                defaults=project_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created project: {project.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Project already exists: {project.title}')
                )
