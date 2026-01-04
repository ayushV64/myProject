from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models.student import Student
from .models.teacher import Teacher

# Create your views here.
@login_required(login_url='/login/')
def home(request):
    students = Student.objects.filter(user = request.user)
    serialized_students = []
    
    total_students = len(students)
    for s in students:
        serialized_students.append(s.get_data())

    context = {
        'students': serialized_students,
        'total': total_students
    }

    return render(request, "home.html", context) 

def teacher_view(request):
    teachers = Teacher.objects.filter(user = request.user)
    serialized_teachers = []
    total_teachers = len(teachers)
    for t in teachers:
        serialized_teachers.append(t.get_data())

    context={
        'teachers': serialized_teachers,
        'total': total_teachers
    }

    return render(request, "teacher.html", context)

def adder(request):
    if request.method == "POST":
        form_type = request.POST.get("form_type")
        if form_type == "teacher":
            teacher_name = request.POST.get("teacherName")
            subject = request.POST.get("subject")

            teacher_instance, created = Teacher.objects.get_or_create(
                user = request.user,
                name = teacher_name,
                subject = subject
            )
            teacher_instance.save()
            return redirect("teacherPage")

        else:
            student_name = request.POST.get("studentName")
            roll_number = request.POST.get("rollno")
            percentage = request.POST.get("percentage")
            profile_pic = request.FILES.get("image")

            student_instance, created = Student.objects.get_or_create(
                user = request.user,
                name = student_name,
                roll_number = roll_number,
                percentage = percentage,
                image = profile_pic,
            )
            student_instance.save()
            return redirect("home")

    return render(request, "adder.html")

def update(request, role, id):
    if role == "student":
        instance = Student.objects.get(id = id)
    elif role == "teacher":
        instance = Teacher.objects.get(id = id)
    else:
        return redirect("home")
    
    if request.method == "POST":
        if role == "student":
            name = request.POST.get('studentName')
            roll_number = request.POST.get('rollno')
            percentage = request.POST.get('percentage')

            instance.name = name
            instance.roll_number = roll_number
            instance.percentage = percentage
        else:
            name = request.POST.get('teacherName')
            subject = request.POST.get('subject')

            instance.name = name
            instance.subject = subject
        profile_pic = request.FILES.get('image')
        if profile_pic:
            instance.image = profile_pic

        instance.save()
        return redirect("home")

    return render(request, "updatePage.html", {"instance": instance})

def delete_instance(request, role, id):
    if role == "student":
        student_instance = Student.objects.get(id = id)
        student_instance.delete()
    else:
        teacher_instance = Teacher.objects.get(id = id)
        teacher_instance.delete()
    
    return redirect("home")

def register(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirmPassword')
        
        if User.objects.filter(username = username).exists():
            messages.error(request, "User already exist!")
            return render(request, "registerPage.html")
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return render(request, "register.html")

        # User.objects.create_user(username = username, password = password)
        request.session['session_data'] = {
            "username": username,
            "email": email,
            "password": password,
        }

        return redirect("UploadProfilePhoto")


    return render(request, "registerPage.html")

def profile_pic_view(request):
    if request.method == "POST":
        session_data = request.session['session_data']
        image = request.FILES.get('image')
        user = User.objects.create_user(
            username = session_data["username"],
            email = session_data["email"],
            password = session_data["password"]
        )

        del request.session["session_data"]
        return redirect("loginPage")

    return render(request, "ProfileImage.html")

def login_page(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username, password = password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid Username or Password")
        

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("loginPage")