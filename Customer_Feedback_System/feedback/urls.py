from django.urls import path, include
from . import views


# url confs
urlpatterns = [
    path('', views.list_feedback, name='list_feedback'),
    path('create/', views.create_feedback, name='create_feedback'),
    path('<int:feedback_id>/edit/', views.edit_feedback, name='edit_feedback'),
    path('<int:feedback_id>/delete/', views.delete_feedback, name='delete_feedback'),
    path('register/', views.register, name='register'),
] 
