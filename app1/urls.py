from django.urls import path
from app1.views import *
app_name="app1"

urlpatterns = [
    path('student_htmlform/',student_htmlform,name='student_htmlform'),
    path('student_djangoforms/',student_djangoforms,name='student_djangoforms'),
    path('SWmodelform/',SWmodelform,name='SWmodelform'),
    
    
]



