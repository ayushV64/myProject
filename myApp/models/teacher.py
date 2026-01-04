from .profile import Person
from django.db import models

class Teacher(Person):
    subject = models.CharField(max_length=100)

    def get_role(self):
        return "Teacher"
    
    def get_data(self):
        return {
            "id":self.id,
            "name": self.name,
            "subject" : self.subject,
            "role" : self.get_role(),
        }

    def __str__(self):
        return self.name