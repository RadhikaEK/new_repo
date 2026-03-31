from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login
from django.contrib import messages
from .forms import SigupForm

# Create your views here.

def signup(request):
    if request.method=='POST':
        form=SigupForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('home')
    else:
        form=SigupForm()

    return render(request,'signup_forms.html',{'x':form})




def home_page(request):
    return render(request,'home_page.html')


def success(request):
    return render(request,'success.html')


def login_page(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=uname,password=password)
        if user is not None:
            login(request,user)
            return redirect('/teacher_app/success/')
        else:
            messages.error(request,'Invalid username or password ')
    return render(request,'login_page.html')






from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer

class BookView(viewsets.ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializer