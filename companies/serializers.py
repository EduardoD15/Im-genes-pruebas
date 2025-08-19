from rest_framework import serializers
from .models import Company
import cloudinary.uploader

class CompanySerializer(serializers.ModelSerializer):
    image_url = serializers.ReadOnlyField()
    
    class Meta:
        model = Company
        fields = ['id', 'name', 'image', 'image_url', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'image_url']
    
    def create(self, validated_data):
        """
        Crear una nueva empresa
        """
        return Company.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        """
        Actualizar una empresa existente
        Si se proporciona una nueva imagen, elimina la anterior de Cloudinary
        """
        # Si hay una nueva imagen y ya existía una anterior, eliminar la anterior
        if 'image' in validated_data and validated_data['image'] and instance.image:
            try:
                # Eliminar la imagen anterior de Cloudinary
                old_public_id = instance.image.public_id
                cloudinary.uploader.destroy(old_public_id)
            except Exception as e:
                print(f"Error al eliminar imagen anterior: {e}")
        
        # Actualizar los campos
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        instance.save()
        return instance

class CompanyCreateSerializer(serializers.ModelSerializer):
    """
    Serializer específico para la creación con validaciones adicionales
    """
    class Meta:
        model = Company
        fields = ['name', 'image']
    
    def validate_name(self, value):
        """
        Validar que el nombre no esté vacío y sea único
        """
        if not value.strip():
            raise serializers.ValidationError("El nombre de la empresa no puede estar vacío.")
        
        # Verificar si ya existe una empresa con ese nombre
        if Company.objects.filter(name__iexact=value.strip()).exists():
            raise serializers.ValidationError("Ya existe una empresa con este nombre.")
        
        return value.strip()
    
    def validate_image(self, value):
        """
        Validar el archivo de imagen
        """
        if value:
            # Verificar el tamaño del archivo (máximo 5MB)
            if value.size > 5 * 1024 * 1024:
                raise serializers.ValidationError("La imagen no debe superar los 5MB.")
            
            # Verificar el tipo de archivo
            allowed_types = ['image/jpeg', 'image/png', 'image/jpg', 'image/webp']
            if hasattr(value, 'content_type') and value.content_type not in allowed_types:
                raise serializers.ValidationError("Solo se permiten imágenes en formato JPEG, PNG o WebP.")
        
        return value