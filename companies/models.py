from django.db import models
from cloudinary.models import CloudinaryField
from django.utils import timezone

class Company(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nombre de la empresa")
    image = CloudinaryField(
        'image',
        folder='companies/',  # Las imágenes se guardarán en la carpeta 'companies' en Cloudinary
        null=True, 
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Fecha de actualización")
    
    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = "Empresas"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
    
    @property
    def image_url(self):
        """
        Devuelve la URL de la imagen almacenada en Cloudinary
        """
        if self.image:
            return self.image.url
        return None
    
    def delete(self, *args, **kwargs):
        """
        Override del método delete para eliminar la imagen de Cloudinary
        cuando se elimina la empresa
        """
        if self.image:
            # Eliminar la imagen de Cloudinary
            try:
                import cloudinary.uploader
                public_id = self.image.public_id
                cloudinary.uploader.destroy(public_id)
            except Exception as e:
                print(f"Error al eliminar imagen de Cloudinary: {e}")
        
        super().delete(*args, **kwargs)