from django.shortcuts import render
from django.http import HttpResponse
from app1.models import *
from app1.forms import *

#HTML Forms
def student_htmlform(request):
    if request.method=='POST':
        name=request.POST['na']
        id=request.POST['sid']
        loc=request.POST['sl']
        CSO=Student.objects.get_or_create(sname=name,sid=id,sloc=loc)
        if CSO[1]:
            return HttpResponse(f"Inserted success into Student Model")
        return HttpResponse(f"Not Inserted")
        
    return render (request,'student_htmlform.html')

#Django Forms
def student_djangoforms(request):
    ESDF=StudentDjangoForm()
    d={'ESDF':ESDF}
    if request.method=='POST':
        CD=StudentDjangoForm(request.POST)
        if CD.is_valid():
            sid=CD.cleaned_data['sid']
            sname=CD.cleaned_data['sname']
            sloc=CD.cleaned_data['sloc']
            CSO=Student.objects.get_or_create(sname=sname,sid=sid,sloc=sloc)
            if CSO[1]:
                return HttpResponse("Inserted success into Student Model")
            return HttpResponse(f"Not Inserted")
        return HttpResponse(f"Data is not Valid")
    return render(request,'student_djangoforms.html',d) 

#Model Forms
def SWmodelform(request):
    ESO=StudentModelForm()
    EWO=WebpageModelForm()
    d={'ESO':ESO,'EWO':EWO}
    
    if request.method=='POST':
        NCSO=StudentModelForm(request.POST)
        NWSO=WebpageModelForm(request.POST)
        if NCSO.is_valid() and NWSO.is_valid():
            MSO=NCSO.save(commit=False)
            MWO=NWSO.save(commit=False)
            sid=MSO
            MWO.sid=sid
            
            MSO.save()
            MWO.save()
            return HttpResponse("Inserted into Student and Webpage is Success")
        return HttpResponse("Invalid data")
    return render(request,'SWmodelform.html',d)
