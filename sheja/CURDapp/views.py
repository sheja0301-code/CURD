from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    students = Student.objects.all()
    return render(request, 'CURDapp/home.html', {'students': students})

def add(request):
    if request.method == 'POST':
        Student.objects.create(name=request.POST['name'], email=request.POST['email'])
    return redirect('home')

def update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.save()
        return redirect('home')
    return render(request, 'CURDapp/update.html', {'student': student})

def delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.delete()
    return redirect('home')