from django import forms
from app1.models import *

#creation for Django forms
class StudentDjangoForm(forms.Form):
    sid=forms.IntegerField()
    sname=forms.CharField()
    sloc=forms.CharField()
    
class WebpageDjangoForm(forms.Form):
    sid=forms.ModelChoiceField(queryset=Student.objects.all())
    school=forms.CharField()
    principal=forms.CharField()

#creation for Model forms
class StudentModelForm(forms.ModelForm):
    class Meta:
        model=Student
        fields='__all__'
class WebpageModelForm(forms.ModelForm):
    class Meta:
        model=Webpage
        fields=['school','principal']
    
    
    
