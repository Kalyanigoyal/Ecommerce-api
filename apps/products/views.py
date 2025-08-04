from rest_framework import generics, permissions
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.cache import cache
from django.conf import settings
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer, ProductListSerializer
from .filters import ProductFilter

class CategoryListCreateView(generics.ListCreateAPIView):
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        # Try to get from cache first
        categories = cache.get('categories_list')
        if categories is None:
            categories = Category.objects.prefetch_related('products').all()
            cache.set('categories_list', categories, settings.CACHE_TIMEOUT)
        return categories

    def perform_create(self, serializer):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Only admin users can create categories")
        serializer.save()

class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_update(self, serializer):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Only admin users can update categories")
        serializer.save()

    def perform_destroy(self, instance):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Only admin users can delete categories")
        instance.delete()

class ProductListCreateView(generics.ListCreateAPIView):
    filterset_class = ProductFilter
    filter_backends = [DjangoFilterBackend]
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        # Try to get from cache first
        products = cache.get('products_list')
        if products is None:
            products = Product.objects.select_related('category').all()
            cache.set('products_list', products, settings.CACHE_TIMEOUT)
        return products

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ProductListSerializer
        return ProductSerializer

    def perform_create(self, serializer):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Only admin users can create products")
        serializer.save()

class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_object(self):
        product_id = self.kwargs['pk']
        product = cache.get(f'product_{product_id}')
        if product is None:
            product = Product.objects.select_related('category').get(pk=product_id)
            cache.set(f'product_{product_id}', product, settings.CACHE_TIMEOUT)
        return product

    def perform_update(self, serializer):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Only admin users can update products")
        serializer.save()

    def perform_destroy(self, instance):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Only admin users can delete products")
        instance.delete()
