# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date: 05-12-2026

## AIM
To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM
1. Create a Django project and an application.
2. Define the Student model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the home() view to retrieve and display all student records.
6. Create the add() view to insert a new student record into the database.
7. Create the update() view to modify an existing student record using its ID.
8. Create the delete() view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM

### models.py
```
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name
```

### views.py
```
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
```

### urls.py
```
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add, name='add'),
    path('update/<int:id>/', views.update, name='update'),
    path('delete/<int:id>/', views.delete, name='delete'),
]
```

### home.html
```
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Student Records</title>
    <style>
        body { font-family: Arial; margin: 40px; background: #f4f6f8; }
        table { border-collapse: collapse; width: 60%; background: white; }
        th, td { border: 1px solid #999; padding: 8px; text-align: left; }
        th { background: #2c3e50; color: white; }
        input { padding: 6px; margin: 4px; }
    </style>
</head>
<body>
    <h1>Student Records (CRUD)</h1>

    <h3>Add Student</h3>
    <form method="POST" action="{% url 'add' %}">
        {% csrf_token %}
        <input type="text" name="name" placeholder="Name" required>
        <input type="email" name="email" placeholder="Email" required>
        <input type="submit" value="Add">
    </form>

    <h3>All Students</h3>
    <table>
        <tr><th>ID</th><th>Name</th><th>Email</th><th>Actions</th></tr>
        {% for s in students %}
        <tr>
            <td>{{ s.id }}</td>
            <td>{{ s.name }}</td>
            <td>{{ s.email }}</td>
            <td>
                <a href="{% url 'update' s.id %}">Update</a>
                <form method="POST" action="{% url 'delete' s.id %}" style="display:inline;">
                    {% csrf_token %}
                    <input type="submit" value="Delete">
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
```

### update.html
```
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Update Student</title></head>
<body style="font-family: Arial; margin: 40px;">
    <h1>Update Student</h1>
    <form method="POST">
        {% csrf_token %}
        <input type="text" name="name" value="{{ student.name }}" required>
        <input type="email" name="email" value="{{ student.email }}" required>
        <input type="submit" value="Update">
    </form>
    <br><a href="{% url 'home' %}">Back</a>
</body>
</html>
```

## OUTPUT

![alt text](<Screenshot 2026-12-05 234155.png>)


## RESULT
A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records.