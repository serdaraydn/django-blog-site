from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

#http://127.0.0.1:8000 => index
#http://127.0.0.1:8000/index => index
#http://127.0.0.1:8000/blogs => index
#http://127.0.0.1:8000/blogs/3 => index


urlpatterns=[
path("",views.index, name='home'),
path("index",views.index),
path("blogs",views.blogs, name='blogs'),
path("blogs/<slug:slug>",views.blog_details, name='blog_details'),
path("blogs/category/<slug:slug>",views.blogs_by_category,name="blogs_by_category"),    
path("blogs/<slug:slug>", views.blog_details,name='blog_details' ),
path("about",views.about, name='about'),
]   + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)