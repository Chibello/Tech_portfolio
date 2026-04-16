from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Project, Skill, Experience, Profile
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Project, Skill, Experience, Profile

# Create your views here.

from django.shortcuts import render, get_object_or_404
from .models import Profile, Project, Skill, Experience

def home(request):
    # Get the first profile (you should only have one)
    profile = Profile.objects.first()
    
    # Get featured projects
    projects = Project.objects.filter(featured=True).order_by('-created_at')[:6]
    
    # Get all skills
    skills = Skill.objects.all()
    
    # Get all experiences
    experiences = Experience.objects.all().order_by('-start_date')
    
    context = {
        'profile': profile,
        'projects': projects,
        'skills': skills,
        'experiences': experiences,
    }
    return render(request, 'portfolio/home.html', context)

def about(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    experiences = Experience.objects.all().order_by('-start_date')
    
    context = {
        'profile': profile,
        'skills': skills,
        'experiences': experiences,
    }
    return render(request, 'portfolio/about.html', context)

def project_list(request):
    projects = Project.objects.all().order_by('-created_at')
    context = {
        'projects': projects,
    }
    return render(request, 'portfolio/project_list.html', context)

def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    context = {
        'project': project,
    }
    return render(request, 'portfolio/project_detail.html', context)




def home(request):
    projects = Project.objects.filter(featured=True).order_by('-created_at')[:6]
    skills = Skill.objects.all()
    experiences = Experience.objects.all().order_by('-start_date')
    profile = Profile.objects.first()
    
    context = {
        'projects': projects,
        'skills': skills,
        'experiences': experiences,
        'profile': profile,
    }
    return render(request, 'portfolioo/home.html', context)

##-----------------------------------------------------------------##

def project_list(request):
    projects = Project.objects.all().order_by('-created_at')
    return render(request, 'portfolioo/project_list.html', {'projects': projects})

##------------------------------------------------------------------##

def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    return render(request, 'portfolioo/project_detail.html', {'project': project})

##------------------------------------------------------------------##

def about(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    experiences = Experience.objects.all().order_by('-start_date')
    
    context = {
        'profile': profile,
        'skills': skills,
        'experiences': experiences,
    }
    return render(request, 'portfolioo/about.html', context)

##-----------------------------------------------------------------##


