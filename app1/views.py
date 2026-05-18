from django.shortcuts import render, redirect,get_object_or_404
from .models import Student
from django.contrib import messages


def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})


def add_students(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')

        if not name or not age or not course:
            messages.error(request, "All fields are required")
            return redirect('add_students')

        Student.objects.create(
            name=name,
            age=int(age),
            course=course,
        )

        messages.success(request, "Student added successfully")
        return redirect('home')

    return render(request, 'add_students.html')


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    
    if request.method =="POST":
     student.delete()
     messages.success(request, "Student deleted successfully")
     return redirect('home')
    
    return render(request, 'delete.html',{'student':student})

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    
    if request.method =="POST":
        student.name = request.POST.get('name')
        student.age =int ( request.POST.get('age'))
        student.course = request.POST.get('course')
        student.save()
        
        messages.success(request, "Student updated successfully")
        return redirect('home')
    return render(request, 'update.html',{'student':student})

    
    

    