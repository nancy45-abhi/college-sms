
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render
from django.http import JsonResponse
from .models import Notification
from django.shortcuts import redirect
# Create your views here.

def index(request):
    return render(request, "Home/index.html")

def student_list(request):
    return render(request, 'home/student_list.html'),

def add_student(request):
    context = {}
    return render(request, 'dashboard/add-student.html',context),

def login_view(request):
    return render(request, 'login.html'),

def signup_view(request):
    return render(request, 'signup.html'),

def forgot_password_view(request):
    return render(request, 'forgot-password.html'),

def dashboard(request):
    unread_notification = Notification.objects.filter(user=request.user, is_read=False)
    unread_notification_count = unread_notification.count()
    return render(request, "students/student-dashboard.html")

def index(request):
    return render(request, "authentication/login.html")

def mark_notification_as_read(request):
    if request.method == 'POST':
        notification = Notification.objects.filter(user=request.user, is_read=False)
        notification.update(is_read=True)
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden()

def clear_all_notification(request):
    if request.method == "POST":
        notification = Notification.objects.filter(user=request.user)
        notification.delete()
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden

def dashboard(request):
    unread_notification = Notification.objects.filter(user=request.user, is_read=False)
    unread_notification_count = unread_notification.count()
    return render(request, "students/student-dashboard.html")

def index(request):
    return render(request, "authentication/login.html")

def mark_notification_as_read(request):
    if request.method == 'POST':
        notification = Notification.objects.filter(user=request.user, is_read=False)
        notification.update(is_read=True)
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden()

def clear_all_notification(request):
    if request.method == "POST":
        notification = Notification.objects.filter(user=request.user)
        notification.delete()
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden

def student_dashboard(request):
    return render(request, 'students/student-dashboard.html')

def edit_student(request):
    return render(request, 'students/edit-student.html')

def student_details(request):
    return render(request, 'students/student-details.html')

def home(request):
  return redirect('login')

