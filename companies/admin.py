from django.contrib import admin
from .models import Company

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'has_image', 'created_at', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['name']
    readonly_fields = ['created_at', 'updated_at', 'image_url']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Información básica', {
            'fields': ('name', 'image')
        }),
        ('Información adicional', {
            'fields': ('image_url', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def has_image(self, obj):
        """
        Mostrar si la empresa tiene imagen
        """
        return bool(obj.image)
    
    has_image.boolean = True
    has_image.short_description = 'Tiene imagen'