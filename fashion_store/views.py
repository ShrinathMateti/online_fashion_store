from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
from .models import Product,Category
from django.db.models import Q

def home(request):
    return render(request,'index.html')


def register(request):
    if request.method=='POST':
        username=request.POST['username']
        email=request.POST['email']
        password1=request.POST['password']
        password2=request.POST['confirm-password']
        

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return render(request, 'register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "User Already Exists.")
            return render(request,'register.html')
            
        if User.objects.filter(email=email).exists():
            messages.error(request,"Email Already Registered.")
            return render(request,'register.html')
        
        user=User.objects.create_user(username=username,email=email,password=password1)
        user.save()
        
        return redirect('login_user')
        
        
    return render(request,'register.html')
    
    
def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user) 
            return redirect('home')
        else:
            messages.error(request,('Invalid username or password'))
            return redirect('login_user') 
    else:    
       return render(request, 'login.html') 


def logout_user(request):
    logout(request)
    return redirect('home')


def change_password(request):
    return render(request,'change_password.html')

def all(request):
    products = Product.objects.all()
    return render(request,'all.html',{'products':products})

def category(request,foo):
    foo=foo.replace('-','')
    try:
        category=Category.objects.get(name=foo)
        products=Product.objects.filter(category=category)
        return render(request,'category.html',{'products':products,'category':category})
    except:
        messages.success(request,('That Category Does Not Exist...'))
        return redirect('home')
        

def detail(request,id):
    product = get_object_or_404(Product,id=id)
    return render(request,'detail.html',{'product':product})

def search(request):
    if request.method == 'POST':
        searched = request.POST['search']
        searched = Product.objects.filter(Q(title__icontains=searched)| Q(detail__icontains=searched) )
        if not searched:
          return render(request,'search.html')  
        else:
         return render(request,'search.html',{'searched':searched})
    else:
        return render(request,'search.html')
    

def cart_summary(request):
    return render(request,'cart_summary.html')

def checkout(request):
    return render(request,'checkout.html')

