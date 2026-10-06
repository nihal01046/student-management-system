from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib import messages


def home(request):
    students = Student.objects.all().order_by('-id')
    total_students = students.count()
    courses = set(s.course.strip() for s in students if s.course)
    total_courses = len(courses)
    avg_age = round(sum(s.age for s in students) / total_students, 1) if total_students > 0 else 0

    context = {
        'students': students,
        'total_students': total_students,
        'total_courses': total_courses,
        'avg_age': avg_age,
        'available_courses': sorted(list(courses)),
    }
    return render(request, 'home.html', context)


def add_students(request):
    if request.method == "POST":
        name = request.POST.get('name', '').strip()
        age_raw = request.POST.get('age', '').strip()
        course = request.POST.get('course', '').strip()

        if not name or not age_raw or not course:
            messages.error(request, "All fields are required.")
            return render(request, 'add_students.html', {'name': name, 'age': age_raw, 'course': course})

        try:
            age = int(age_raw)
            if age <= 0 or age > 120:
                messages.error(request, "Please enter a valid age between 1 and 120.")
                return render(request, 'add_students.html', {'name': name, 'age': age_raw, 'course': course})
        except ValueError:
            messages.error(request, "Age must be a valid number.")
            return render(request, 'add_students.html', {'name': name, 'age': age_raw, 'course': course})

        Student.objects.create(
            name=name,
            age=age,
            course=course,
        )

        messages.success(request, f"Student '{name}' added successfully.")
        return redirect('home')

    return render(request, 'add_students.html')


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"Student '{name}' deleted successfully.")
        return redirect('home')

    return render(request, 'delete.html', {'student': student})


def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        name = request.POST.get('name', '').strip()
        age_raw = request.POST.get('age', '').strip()
        course = request.POST.get('course', '').strip()

        if not name or not age_raw or not course:
            messages.error(request, "All fields are required.")
            return render(request, 'update.html', {'student': student})

        try:
            age = int(age_raw)
            if age <= 0 or age > 120:
                messages.error(request, "Please enter a valid age between 1 and 120.")
                return render(request, 'update.html', {'student': student})
        except ValueError:
            messages.error(request, "Age must be a valid number.")
            return render(request, 'update.html', {'student': student})

        student.name = name
        student.age = age
        student.course = course
        student.save()

        messages.success(request, f"Student '{student.name}' updated successfully.")
        return redirect('home')

    return render(request, 'update.html', {'student': student})



    
    

    