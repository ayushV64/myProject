from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name = "home"),
    path('teachers/', views.teacherView, name = "teacherPage"),
    path('adder/', views.adder, name= "adder"),
    path('UploadProfilePhoto/', views.ProfilePicView, name= "UploadProfilePhoto"),
    path('updateStudent/<str:role>/<int:id>/', views.update, name= "updateStudent"),
    path('deleteStudent/<str:role>/<int:id>/', views.deleteStudent, name= "deleteStudent"),
    path('register/', views.register, name= "register"),
    path('login/', views.login_page, name = "loginPage"),
    path('logout/', views.logoutView, name = "logout_View"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
