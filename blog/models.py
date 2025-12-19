from django.db import models
from django.utils.text import slugify
from ckeditor.fields import RichTextField
# Create your models here.

class categories(models.Model):
    name=models.CharField(max_length=150)
    slug= models.SlugField(null=False, blank=True,unique=True, db_index=True, editable=False)

    def save(self,*args,**kwargs):
        self.slug=slugify(self.name)
        super().save(*args,**kwargs)


    def __str__(self):
        return f"{self.name}" 


class blog(models.Model):
    title=models.CharField(max_length=100)
    image=models.ImageField(upload_to="blogs")
    description=RichTextField()
    is_active=models.BooleanField(default=False)
    is_home=models.BooleanField(default=False)
    categories=models.ManyToManyField(categories)
    slug= models.SlugField(null=False, blank=True,unique=True, db_index=True, editable=False)
    def __str__(self):
        return f"{self.title}"
    
    def save(self,*args,**kwargs):
        self.slug=slugify(self.title)
        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.title}" 

