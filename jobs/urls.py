from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),

    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('jobs/', views.job_list, name='job_list'),
    path('job/<int:pk>/', views.job_detail, name='job_detail'),
    path('post/', views.post_job, name='post_job'),
    path('apply/<int:pk>/', views.apply_job, name='apply_job'),

    path('dashboard/', views.recruiter_dashboard, name='dashboard'),
    path('status/<int:app_id>/<str:status>/', views.update_status),
]
