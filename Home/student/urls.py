from django.contrib import admin
from django.urls import path,include
from . import views


urlpatterns = [
    path('', views.student_list, name='student_list'),  # Root path for list
    path('add/', views.add_student, name='add_student'),
    path('edit-student/<slug:slug>/', views.edit_student, name='edit_student'),
    path('delete/<slug:slug>/', views.delete_student, name='delete_student'),
    path('student-details/', views.student_details, name='student_details'),
    path('students/<int:pk>/', views.view_student, name='view_student')
]



