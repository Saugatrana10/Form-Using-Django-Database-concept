from django.shortcuts import render,redirect
from .models import Form
from .models import Signinform
from django.http import HttpResponse
# Create your views here.
def form(request):
    if request.method == 'POST':
        data=request.POST
        e=data['email']
        p=data['password']
        var = Form(email=e, password=p)
        var.save()
        return render(request,'thanks.html')
    return render(request,'form.html')

def signin(request):
    if request.method == 'POST':
        data=request.POST
        username=data['username']
        email=data['email']
        password=data['password']
        var=Signinform(username=username,email=email,password=password)
        var.save()
        return render(request,'congrats.html')
    return render(request,'signin.html')