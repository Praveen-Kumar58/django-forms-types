from django.db import models

class Student(models.Model):
    sid=models.IntegerField(primary_key=True)
    sname=models.CharField()
    sloc=models.CharField()
    def __str__(self):
        return self.sname
    
class Webpage(models.Model):
    sid=models.ForeignKey(Student,on_delete=models.CASCADE)
    school=models.CharField()
    principal=models.CharField()
    def __str__(self):
        return str(self.school)
    
    