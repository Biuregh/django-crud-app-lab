from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('signup/', views.SignUpView.as_view(), name='signup'),

    path('plants/', views.PlantListView.as_view(), name='plant_list'),
    path('plants/new/', views.PlantCreateView.as_view(), name='plant_create'),
    path('plants/<int:pk>/', views.PlantDetailView.as_view(), name='plant_detail'),
    path('plants/<int:pk>/edit/', views.PlantUpdateView.as_view(), name='plant_update'),
    path('plants/<int:pk>/delete/', views.PlantDeleteView.as_view(), name='plant_delete'),

    path('waterings/', views.WateringListView.as_view(), name='watering_list'),
    path('waterings/new/', views.WateringCreateView.as_view(), name='watering_create'),
    path('waterings/<int:pk>/edit/', views.WateringUpdateView.as_view(), name='watering_update'),
    path('waterings/<int:pk>/delete/', views.WateringDeleteView.as_view(), name='watering_delete'),

    path('tags/', views.TagListView.as_view(), name='tag_list'),
    path('tags/new/', views.TagCreateView.as_view(), name='tag_create'),
    path('tags/<int:pk>/edit/', views.TagUpdateView.as_view(), name='tag_update'),
    path('tags/<int:pk>/delete/', views.TagDeleteView.as_view(), name='tag_delete'),

    path('plants/<int:plant_id>/add_tag/<int:tag_id>/', views.add_tag_to_plant, name='add_tag_to_plant'),
    path('plants/<int:plant_id>/remove_tag/<int:tag_id>/', views.remove_tag_from_plant, name='remove_tag_from_plant'),
]
