from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from .forms import BlogForm

# Create your views here.
def index(request):
    blogs = Blog.objects.all().order_by('-published_at')
    return render(request, "index.html",{'blogs':blogs})

def login_view(request):
    if request.method == "POST":
        un = request.POST.get('username')
        pwd = request.POST.get('password')
        try:
            user = LoginInfo.objects.get(username=un, password=pwd)
            if user:
                request.session['adminid'] = user.username
                request.session.set_expiry(0)
                messages.success(request,"Logged in Successfully")
                return redirect('admindash')
        except LoginInfo.DoesNotExist:
            messages.error(request, "Invalid username or password")
            return redirect('login')
    return render(request, "login.html")


def admindash(request):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    blog_count = Blog.objects.all().count()
    return render(request, "admindash.html", {'blog_count':blog_count})


def addblog(request):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    form = BlogForm()
    if request.method == "POST":
        form = BlogForm(request.POST,request.FILES)
        if form.is_valid:
            form.save()
            messages.success(request, "Blog added successfully")
            return redirect('addblog')
    return render(request, "addblog.html", {'form': form})

def logout_view(request):
    if 'adminid' in request.session:
        del request.session['adminid']
        messages.success(request, "Logged out successfully")
        return redirect('login')
    return redirect('login')


def viewblogs(request):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    blogs = Blog.objects.all().order_by('-published_at')
    return render(request, "viewblogs.html",{'blogs':blogs})

def readblog(request,id):
    blog = Blog.objects.get(id=id)
    return render(request, "readblog.html", {"blog":blog})

def editblog(request,id):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    blog = Blog.objects.get(id=id)
    form = BlogForm(instance=blog)
    if request.method == "POST":
        data = BlogForm(request.POST, request.FILES, instance=blog)
        if data.is_valid():
            data.save()
            messages.success(request,"Blog Updated successfully")
            return redirect('viewblogs')
    return render(request, "editblog.html", {'form':form})

def delblog(request,id):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    blog = Blog.objects.get(id=id)
    blog.delete()
    messages.success(request,"Blog Deleted successfully ! ")
    return redirect('viewblogs')