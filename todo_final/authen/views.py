from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.
def login_(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        u=authenticate(username=username,password=password)
        print(u)
        if u is not None:
            login(request,u)
            return redirect('home')

    return render(request,'login_.html')


def register(request):

    if request.method=='POST':
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        print(username,password)

        us_list=[]
        us=User.objects.all()
        for i in us:
            us_list+=[i.username]
        
        if username not in us_list:

            u=User.objects.create_user(username=username,email=email,password=password)
            return render(request,'unique.html',{'us':username})

    return render(request,'register.html')



def logout_(request):
    logout(request)

    return redirect('login_')


def contact(request):
    return render(request,'contact.html')







