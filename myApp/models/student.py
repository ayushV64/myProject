from .profile import Person
from django.db import models

class Student(Person):
    roll_No = models.CharField(max_length=20)
    percentage = models.IntegerField(default = 0, db_column="percentage")

    @property
    def percentage_value(self):
        return self.percentage
    
    #setter
    @percentage_value.setter
    def percentage_value(self, value):
        self.percentage = value
    
    def grade(self):
        if self.percentage > 80:
            return "A"
        elif self.percentage > 60:
            return "B"
        elif self.percentage > 40:
            return "C"
        else:
            return "F"
        
    def get_role(self):
        return "Student"
    
    def get_data(self):
        return {
            "id": self.id,
            "name": self.name,
            "roll" : self.roll_No,
            "Percentage" : self.percentage,
            "grade" : self.grade(),
            "role" : self.get_role(),
        }

    def __str__(self):
        return self.name
    