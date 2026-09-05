from django.contrib import admin
from .models import Post, Category
# Register your models here.
admin.site.register(Post)
admin.site.register(Category)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')

class PostAdmin(admin.ModelAdmin):
    list_display =(
        'title',
        'category',
        'author',
        'is_published',
        'created_at'
    )
    list_filter = (
        'category',
        'is_published'
    )
    search_fields =('title',)