from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('subscribe/', views.subscribe, name='subscribe'),
    path('categories/', views.category_list, name='category_list'),
    path('tags/', views.tag_list, name='tag_list'),
    path('<int:year>/<int:month>/<int:day>/<slug:slug>/', views.post_detail, name='post_detail'),
    path('category/<slug:category_slug>/', views.post_list, name='posts_by_category'),
    path('tag/<slug:tag_slug>/', views.post_list, name='posts_by_tag'),
]
