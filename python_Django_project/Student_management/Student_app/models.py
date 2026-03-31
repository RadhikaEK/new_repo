from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=300)
    age=models.IntegerField()
    address=models.CharField(max_length=100)
    Photo=models.ImageField(upload_to='Std_img/')


    def __str__(self):
        return self.name