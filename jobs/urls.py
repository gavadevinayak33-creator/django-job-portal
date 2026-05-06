from django.urls import path
from . import views



urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('notifications/', views.notifications, name='notifications'),
    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),
    path('candidates/<int:job_id>/', views.candidates, name='candidates'),
    path('', views.jobs, name='jobs'),
    path('add-job/', views.add_job, name='add_job'),
    path('edit-job/<int:id>/', views.edit_job, name='edit_job'),
    path('delete-job/<int:id>/', views.delete_job, name='delete_job'),
    path('add-job/', views.add_job, name='add_job'),
]