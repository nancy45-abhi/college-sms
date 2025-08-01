from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
   path('',views.index, name="index"),
   path('students/list/',views.student_list,name='student_list.html'),
   path('add-student/',views.add_student, name='add_student'),
   path('login/', views.login_view,name='login'),
   path('signup/', views.signup_view,name='signup'),
   path('forgot-password/',views.forgot_password_view ,name='forgot-password'),
   path('dashboard/', views.dashboard, name='dashboard'),
   path('notification/mark-as-read/', views.mark_notification_as_read, name='mark_notification_as_read' ),
   path('notification/clear-all', views.clear_all_notification, name= "clear_all_notification"),
   path('student/edit-student.html/',views.edit_student,name='edit_student'),
   path('student-details.html',views.student_details,name='dashboard_student_details'),

]

