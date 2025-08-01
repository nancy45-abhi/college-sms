from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from django.contrib import messages
from .models import Parent, Student
from django.shortcuts import get_object_or_404
from .models import Notification

# Add Student View
def add_student(request):
    if request.method == "POST":
        # Student info
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        student_id = request.POST.get('student_id')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        student_class = request.POST.get('student_class')
        religion = request.POST.get('religion')
        joining_date = request.POST.get('joining_date')
        mobile_number = request.POST.get('mobile_number')
        admission_number = request.POST.get('admission_number')
        section = request.POST.get('section')
        student_image = request.FILES.get('student_image')

        # Parent info
        father_name = request.POST.get('father_name')
        father_occupation = request.POST.get('father_occupation')
        father_mobile = request.POST.get('father_mobile')
        father_email = request.POST.get('father_email')
        mother_name = request.POST.get('mother_name')
        mother_occupation = request.POST.get('mother_occupation')
        mother_mobile = request.POST.get('mother_mobile')
        mother_email = request.POST.get('mother_email')
        present_address = request.POST.get('present_address')
        permanent_address = request.POST.get('permanent_address')

        # Save parent
        parent = Parent.objects.create(
            father_name=father_name,
            father_occupation=father_occupation,
            father_mobile=father_mobile,
            father_email=father_email,
            mother_name=mother_name,
            mother_occupation=mother_occupation,
            mother_mobile=mother_mobile,
            mother_email=mother_email,
            present_address=present_address,
            permanent_address=permanent_address
        )

        # Save student
        student = Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            student_id=student_id,
            gender=gender,
            date_of_birth=date_of_birth,
            student_class=student_class,
            religion=religion,
            joining_date=joining_date,
            mobile_number=mobile_number,
            admission_number=admission_number,
            section=section,
            student_image=student_image,
            parent=parent
        )
        # Notification & redirect
        create_notification(request.user, f"Added Student: {student.first_name} {student.last_name}")
        messages.success(request, "Student added Successfully")
        return redirect("student_list")
    return render(request, "students/add-student.html")

# Student List View
def student_list(request):
    student_list = Student.objects.select_related('parent').all()
    unread_notification = getattr(request.user, 'notification_set', None)
    if unread_notification:
        unread_notification = unread_notification.filter(is_read=False)
    else:
        unread_notification = []
    context = {
        'student_list': student_list,
        'unread_notification': unread_notification
    }
    return render(request, "students/student.html", context)

# Edit Student View
def edit_student(request, slug):
    student = get_object_or_404(Student, slug=slug)
    parent = getattr(student, 'parent', None)
    if request.method == "POST":
        # Update parent info
        if parent:
            parent.father_name = request.POST.get('father_name')
            parent.father_occupation = request.POST.get('father_occupation')
            parent.father_mobile = request.POST.get('father_mobile')
            parent.father_email = request.POST.get('father_email')
            parent.mother_name = request.POST.get('mother_name')
            parent.mother_occupation = request.POST.get('mother_occupation')
            parent.mother_mobile = request.POST.get('mother_mobile')
            parent.mother_email = request.POST.get('mother_email')
            parent.present_address = request.POST.get('present_address')
            parent.permanent_address = request.POST.get('permanent_address')
            parent.save()
        # Update student info
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.student_id = request.POST.get('student_id')
        student.gender = request.POST.get('gender')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.student_class = request.POST.get('student_class')
        student.religion = request.POST.get('religion')
        student.joining_date = request.POST.get('joining_date')
        student.mobile_number = request.POST.get('mobile_number')
        student.admission_number = request.POST.get('admission_number')
        student.section = request.POST.get('section')
        student_image = request.FILES.get('student_image')
        if student_image:
            student.student_image = student_image
        student.save()
        
        
        messages.success(request, "Student updated successfully")
        return redirect('student_list')
    return render(request, "students/edit-student.html", {'student': student, 'parent': parent})

# Delete Student View
def delete_student(request, slug):
    if request.method == "POST":
        student = get_object_or_404(Student, slug=slug)
        student_name = f"{student.first_name} {student.last_name}"
        student.delete()
        
        return redirect('student_list')
    return HttpResponseForbidden()

# View Student Details
def view_student(request, slug):
    student = get_object_or_404(Student, slug=slug)
    return render(request, "students/student-details.html", {'student': student})

# Teachers Section (basic placeholder)

def student_details(request):
    return render(request, 'students/student-details.html')

from django.shortcuts import get_object_or_404

def login_view(request):
    if request.method == "POST":
        # handle login logic
        pass
    return render(request, 'authentication/login.html') 

def view_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student-details.html', {'student': student})

def create_notification(user, message):
         Notification.objects.create(user=user, message=message)


         