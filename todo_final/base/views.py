from django.shortcuts import render,redirect
from .models import TaskModel,backupModel
from .forms import TaskForms

# Create your views here.
def home(request):
    data=TaskModel.objects.filter(host=request.user)
    
    return render(request,'home.html',{'data':data})


def add(request):

    forms=TaskForms()
    if request.method=='POST':
        form=TaskForms(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        forms=TaskForms(initial={'host':request.user})
    return render(request,'add.html',{'form':forms})


def edit(request,id):
    a=TaskModel.objects.get(id=id)
    if request.method=='POST':
        title_data=request.POST['title']
        dese_data=request.POST['dese']
        print(a)
        a.title=title_data
        a.dese=dese_data
        a.save()
        return redirect('home')
    
    return render(request,'edit.html',{'a':a})
def dele(request,id):
    a=TaskModel.objects.get(id=id)
    backupModel.objects.create(title=a.title,dese=a.dese,host=request.user)
    a.delete()
    return redirect('home')

def history(request):
    data=backupModel.objects.filter(host=request.user)

    return render(request,'history.html',{'data':data})


def restore(request,id):
    data=backupModel.objects.get(id=id)
    TaskModel.objects.create(title=data.title,dese=data.dese,host=request.user)
    data.delete()
    return redirect('home')



def restore_all(request):
    data=backupModel.objects.filter(host=request.user)
    for i in data:
        TaskModel.objects.create(title=i.title,dese=i.dese,host=request.user)
    data.delete()
    return redirect('home')




def dele_all(request):
    data=backupModel.objects.all()
    data.delete()
    return redirect('home')

def dele_pre(request,id):
    data=backupModel.objects.get(id=id)
    data.delete()
    return redirect('home')


