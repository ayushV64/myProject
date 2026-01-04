from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name = "home"),
    path('teachers/', views.teacher_view, name = "teacherPage"),
    path('adder/', views.adder, name= "adder"),
    path('UploadProfilePhoto/', views.profile_pic_view, name= "UploadProfilePhoto"),
    path('updateStudent/<str:role>/<int:id>/', views.update, name= "updateStudent"),
    path('deleteStudent/<str:role>/<int:id>/', views.delete_instance, name= "deleteStudent"),
    path('register/', views.register, name= "register"),
    path('login/', views.login_page, name = "loginPage"),
    path('logout/', views.logout_view, name = "logout"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
