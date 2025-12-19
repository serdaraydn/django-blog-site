from unicodedata import category
from django.http import HttpResponse
from django.shortcuts import render
from blog.models import blog,categories



def index(request):
    contex ={
        "blogs": blog.objects.filter(is_active=True, is_home=True),
        "categories": categories.objects.all()
    }
    return render(request,"blog/index.html", contex)

def blogs(request):
    contex ={
        "blogs": blog.objects.filter(is_active=True),
        "categories": categories.objects.all()
    }
    return render(request,"blog/blogs.html", contex)
def blog_details(request,slug):
    temp=blog.objects.get(slug=slug)
    return render(request,"blog/blog_details.html",{"blog":temp})
def about(request):
    return render(request,"blog/about.html")

def blogs_by_category(request,slug):
    contex={
       "blogs": categories.objects.get(slug=slug).blog_set.filter(is_active=True), 
       # "blogs": blog.objects.filter(is_active=True, category__slug=slug ),
        "categories": categories.objects.all(),
        "selected_category": slug
    }
    return render(request,"blog/blogs.html", contex)