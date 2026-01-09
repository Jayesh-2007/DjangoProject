from django.shortcuts import render
from blog.models import Post
from employee.models import Employee

# Create your views here.
def home(request):
    employee = Employee.objects.all()
    context = {'emp': employee}
    return render(request, 'home.html', context)  
    
def user(request):
    return render(request, 'user.html')  


def blog(request):
    posts = Post.objects.all() # Fetch data
    return render(request, 'blog.html', {'posts': posts})   

# def home(request):
#     employee = Employee.objects.all()
#     context = {'emp': employee}
#     return render(request, 'home.html', context)                 