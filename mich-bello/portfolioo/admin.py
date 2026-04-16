from django.contrib import admin
from django.contrib import admin
from .models import Profile, Project, Skill, Experience


# Register your models here.
from django.contrib import admin
from .models import Profile, Project, Skill, Experience

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email']
    
    def has_add_permission(self, request):
        # Allow only one profile instance
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)
    
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['category']
    list_editable = ['proficiency', 'order']

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['company', 'position', 'start_date', 'end_date', 'current']
    list_filter = ['current', 'start_date']
    search_fields = ['company', 'position']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'project_type', 'featured', 'start_date', 'created_at']
    list_filter = ['project_type', 'featured', 'created_at', 'start_date']
    search_fields = ['title', 'description', 'technologies']
    list_editable = ['featured']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'detailed_description', 'image')
        }),
        ('Project Details', {
            'fields': ('project_type', 'technologies', 'featured')
        }),
        ('URLs', {
            'fields': ('project_url', 'github_url')
        }),
        ('Timeline', {
            'fields': ('start_date', 'end_date')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    def has_add_permission(self, request):
        # Allow only one profile instance
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)