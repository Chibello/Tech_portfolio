from django.core.management.base import BaseCommand
from portfolioo.models import Profile, Skill, Project, Experience
from django.core.files import File
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Create sample data for portfolio'

    def handle(self, *args, **options):
        # Create or update profile
        profile, created = Profile.objects.get_or_create(
            name="Your Name",
            defaults={
                'title': 'Full Stack Developer',
                'bio': 'I am a passionate full-stack developer with expertise in Django, React, and modern web technologies. I love creating efficient, scalable solutions and learning new technologies.',
                'email': 'your.email@example.com',
                'phone': '+1234567890',
                'location': 'Your City, Country',
                'github_url': 'https://github.com/yourusername',
                'linkedin_url': 'https://linkedin.com/in/yourusername',
                'twitter_url': 'https://twitter.com/yourusername',
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created profile'))
        else:
            self.stdout.write(self.style.SUCCESS('Profile already exists'))

        # Create skills
        skills_data = [
            {'name': 'Python', 'proficiency': 90, 'category': 'backend'},
            {'name': 'Django', 'proficiency': 85, 'category': 'backend'},
            {'name': 'JavaScript', 'proficiency': 80, 'category': 'frontend'},
            {'name': 'React', 'proficiency': 75, 'category': 'frontend'},
            {'name': 'PostgreSQL', 'proficiency': 70, 'category': 'database'},
            {'name': 'Docker', 'proficiency': 65, 'category': 'devops'},
        ]
        
        for skill_data in skills_data:
            skill, created = Skill.objects.get_or_create(
                name=skill_data['name'],
                defaults=skill_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created skill: {skill.name}'))

        # Create projects
        projects_data = [
            {
                'title': 'E-Commerce Platform',
                'description': 'A full-featured e-commerce platform with user authentication, product management, and payment integration.',
                'technologies': 'Django React PostgreSQL Stripe',
                'project_type': 'web',
                'featured': True,
            },
            {
                'title': 'Task Management App',
                'description': 'A collaborative task management application with real-time updates and team collaboration.',
                'technologies': 'Django JavaScript WebSocket',
                'project_type': 'web',
                'featured': True,
            },
            {
                'title': 'Weather Forecast Mobile App',
                'description': 'A cross-platform mobile application for weather forecasting with beautiful UI.',
                'technologies': 'React-Native Node.js MongoDB',
                'project_type': 'mobile',
                'featured': False,
            },
        ]
        
        for project_data in projects_data:
            project, created = Project.objects.get_or_create(
                title=project_data['title'],
                defaults=project_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created project: {project.title}'))

        # Create experiences
        experiences_data = [
            {
                'company': 'Tech Company Inc.',
                'position': 'Senior Developer',
                'description': 'Led a team of developers in building scalable web applications. Implemented CI/CD pipelines and improved deployment processes.',
                'start_date': '2022-01-01',
                'current': True,
            },
            {
                'company': 'Startup XYZ',
                'position': 'Full Stack Developer',
                'description': 'Developed and maintained multiple web applications. Worked with modern technologies and agile methodologies.',
                'start_date': '2020-06-01',
                'end_date': '2021-12-31',
                'current': False,
            },
        ]
        
        for exp_data in experiences_data:
            experience, created = Experience.objects.get_or_create(
                company=exp_data['company'],
                position=exp_data['position'],
                defaults=exp_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created experience: {experience.position} at {experience.company}'))

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))


