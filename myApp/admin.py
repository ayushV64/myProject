from django.contrib import admin
from myApp.models import Student, Teacher

# Register your models here.
# admin.site.register(models.profile)
admin.site.register(Student)
admin.site.register(Teacher)