from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.shortcuts import get_object_or_404
from .models import Company
from .serializers import CompanySerializer, CompanyCreateSerializer

class CompanyViewSet(viewsets.ModelViewSet):
    """
    ViewSet que proporciona operaciones CRUD para Company
    """
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def get_serializer_class(self):
        """
        Utilizar diferentes serializers según la acción
        """
        if self.action == 'create':
            return CompanyCreateSerializer
        return CompanySerializer
    
    def list(self, request):
        """
        GET /api/companies/
        Listar todas las empresas
        """
        try:
            companies = self.get_queryset()
            serializer = self.get_serializer(companies, many=True)
            return Response({
                'success': True,
                'message': 'Empresas obtenidas correctamente',
                'data': serializer.data,
                'count': companies.count()
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error al obtener las empresas: {str(e)}',
                'data': []
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def retrieve(self, request, pk=None):
        """
        GET /api/companies/{id}/
        Obtener una empresa específica
        """
        try:
            company = get_object_or_404(Company, pk=pk)
            serializer = self.get_serializer(company)
            return Response({
                'success': True,
                'message': 'Empresa obtenida correctamente',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error al obtener la empresa: {str(e)}',
                'data': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def create(self, request):
        """
        POST /api/companies/
        Crear una nueva empresa
        """
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                company = serializer.save()
                response_serializer = CompanySerializer(company)
                return Response({
                    'success': True,
                    'message': 'Empresa creada correctamente',
                    'data': response_serializer.data
                }, status=status.HTTP_201_CREATED)
            else:
                return Response({
                    'success': False,
                    'message': 'Error en los datos proporcionados',
                    'errors': serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error al crear la empresa: {str(e)}',
                'data': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def update(self, request, pk=None):
        """
        PUT /api/companies/{id}/
        Actualizar completamente una empresa
        """
        try:
            company = get_object_or_404(Company, pk=pk)
            serializer = self.get_serializer(company, data=request.data)
            if serializer.is_valid():
                updated_company = serializer.save()
                return Response({
                    'success': True,
                    'message': 'Empresa actualizada correctamente',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'success': False,
                    'message': 'Error en los datos proporcionados',
                    'errors': serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error al actualizar la empresa: {str(e)}',
                'data': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def partial_update(self, request, pk=None):
        """
        PATCH /api/companies/{id}/
        Actualizar parcialmente una empresa
        """
        try:
            company = get_object_or_404(Company, pk=pk)
            serializer = self.get_serializer(company, data=request.data, partial=True)
            if serializer.is_valid():
                updated_company = serializer.save()
                return Response({
                    'success': True,
                    'message': 'Empresa actualizada correctamente',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'success': False,
                    'message': 'Error en los datos proporcionados',
                    'errors': serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error al actualizar la empresa: {str(e)}',
                'data': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def destroy(self, request, pk=None):
        """
        DELETE /api/companies/{id}/
        Eliminar una empresa
        """
        try:
            company = get_object_or_404(Company, pk=pk)
            company_name = company.name
            company.delete()  # Esto también eliminará la imagen de Cloudinary
            return Response({
                'success': True,
                'message': f'Empresa "{company_name}" eliminada correctamente',
                'data': None
            }, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error al eliminar la empresa: {str(e)}',
                'data': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        GET /api/companies/search/?q=nombre
        Buscar empresas por nombre
        """
        try:
            query = request.query_params.get('q', '')
            if query:
                companies = Company.objects.filter(name__icontains=query)
            else:
                companies = Company.objects.all()
            
            serializer = self.get_serializer(companies, many=True)
            return Response({
                'success': True,
                'message': f'Búsqueda realizada correctamente. Se encontraron {companies.count()} resultados.',
                'data': serializer.data,
                'query': query,
                'count': companies.count()
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error en la búsqueda: {str(e)}',
                'data': []
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)