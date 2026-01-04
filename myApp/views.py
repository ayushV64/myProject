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
    data = []
    
    total_students = len(students)
    for s in students:
        data.append(s.get_data())

    context = {
        'students': data,
        'total': total_students
    }

    return render(request, "home.html", context) 

def teacherView(request):
    teachers = Teacher.objects.filter(user = request.user)
    data = []
    total_students = len(teachers)
    for t in teachers:
        data.append(t.get_data())

    context={
        'teachers': data,
        'total': total_students
    }

    return render(request, "teacher.html", context)

def adder(request):
    if request.method == "POST":
        form_type = request.POST.get("form_type")
        if form_type == "teacher":
            teacherName = request.POST.get("teacherName")
            subject = request.POST.get("subject")

            tea, created = Teacher.objects.get_or_create(
                user = request.user,
                name = teacherName,
                subject = subject
            )
            tea.save()
            return redirect("teacherPage")

        else:
            studentName = request.POST.get("studentName")
            rollNo = request.POST.get("rollno")
            percentage = request.POST.get("percentage")
            profilePic = request.FILES.get("image")

            stu, created = Student.objects.get_or_create(
                user = request.user,
                name = studentName,
                roll_No = rollNo,
                percentage = percentage,
                image = profilePic,
            )
            stu.save()
            return redirect("home")

    return render(request, "adder.html")

def update(request, role, id):
    if role == "student":
        obj = Student.objects.get(id = id)
    elif role == "teacher":
        obj = Teacher.objects.get(id = id)
    else:
        return redirect("home")
    
    if request.method == "POST":
        if role == "student":
            name = request.POST.get('studentName')
            rollNo = request.POST.get('rollno')
            percentage = request.POST.get('percentage')

            obj.name = name
            obj.roll_No = rollNo
            obj.percentage = percentage
        else:
            name = request.POST.get('teacherName')
            subject = request.POST.get('subject')

            obj.name = name
            obj.subject = subject
        profilePic = request.FILES.get('image')
        if profilePic:
            obj.image = profilePic

        obj.save()
        return redirect("home")

    return render(request, "updatePage.html", {"stu": obj})

def deleteStudent(request, role, id):
    if role == "student":
        DeleteStudentObject = Student.objects.get(id = id)
        DeleteStudentObject.delete()
    else:
        DeleteTeacherObject = Teacher.objects.get(id = id)
        DeleteTeacherObject.delete()
    
    return redirect("home")

def register(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('confirmPassword')
        
        if User.objects.filter(username = username).exists():
            messages.error(request, "User already exist!")
            return render(request, "registerPage.html")
        if password != password2:
            messages.error(request, "Passwords do not match")
            return render(request, "register.html")

        # User.objects.create_user(username = username, password = password)
        request.session['sessionData'] = {
            "username": username,
            "email": email,
            "password": password,
        }

        return redirect("UploadProfilePhoto")


    return render(request, "registerPage.html")

def ProfilePicView(request):
    if request.method == "POST":
        data = request.session['sessionData']
        image = request.FILES.get('image')
        user = User.objects.create_user(
            username = data["username"],
            email = data["email"],
            password = data["password"]
        )

        del request.session["sessionData"]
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


def logoutView(request):
    logout(request)
    return redirect("loginPage")