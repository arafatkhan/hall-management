from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('students/', views.student_list, name='student_list'),
    path('students/create/', views.student_create, name='student_create'),
    path('students/<int:pk>/edit/', views.student_edit, name='student_edit'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),
    path('seats/', views.seat_list, name='seat_list'),
    path('allocate/', views.allocate_seat, name='allocate_seat'),
    path('release/<int:allocation_id>/', views.release_seat, name='release_seat'),
    path('allocations/', views.allocation_list, name='allocation_list'),
]