from django.shortcuts import render
from django.http import HttpResponse
from .models import Student
from .forms import StudentForm

# Create your views here.


def std_reg(request):
    if request.method=='POST':
        obj=StudentForm(request.POST,request.FILES)
        if obj.is_valid():
            obj.save()
            return HttpResponse('Data added')
    else:
        obj=StudentForm()
    return render(request,'std.html',{'x':obj})





def msg(request):
    return HttpResponse('hi students')

def demo(request):
    return render(request,'demo.html')


def register(request):
    if request.method=='POST':
        obj=Student()
        obj.name=request.POST.get('n1')
        obj.age=request.POST.get('a1')
        obj.address=request.POST.get('address')
        obj.Photo=request.POST.get('f1')
        obj.save()
    return render(request,'reg.html')




def display(request):
    ob=Student.objects.all()
    return render(request,'view_details.html',{'x':ob})


def delete_row(request,pk):
    obj=Student.objects.get(id=pk).delete()
    return display(request)

def update_details(request,pk):
    obj=Student.objects.get(id=pk)
    if request.method=='POST':
        obj=Student.objects.get(id=pk)
        obj.name=request.POST.get('n1')
        obj.age=request.POST.get('a1')
        obj.address=request.POST.get('address')
        obj.Photo=request.POST.get('f1')
        obj.save()
        return display(request)
    return render(request,'update.html',{'x':obj})





