from django.contrib import admin
from .models import blog, categories
from django.utils.safestring import mark_safe

class Blogadmin(admin.ModelAdmin):
    
    list_display=("title","is_active","is_home" ,"slug" , "selected_categories")# parantez içine alınca admin panelinde görünecek
    list_editable=("is_active","is_home")
    search_fields=("title","description ")
    readonly_fields=("slug",)
    list_filter=("is_active","is_home","categories")

    
    def selected_categories(self, obj):
        categories = obj.categories.all()
        html = "<ul>"
        for category in categories:
            html += f"<li>{category.name}</li>"
        html += "</ul>"
        return mark_safe(html)
    selected_categories.allow_tags = True
class Categoriesadmin(admin.ModelAdmin):
    list_display=("name","slug" )
    readonly_fields=("slug",)
    
admin.site.register(blog,Blogadmin)
admin.site.register(categories, Categoriesadmin)


