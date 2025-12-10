from rest_framework import generics, permissions, filters
from .models import Product
from .serializers import ProductSerializer
from django_filters.rest_framework import DjangoFilterBackend, FilterSet, NumberFilter, CharFilter
from rest_framework.permissions import IsAuthenticated

class ProductFilter(FilterSet):
    minPrice = NumberFilter(field_name='price', lookup_expr='gte')
    maxPrice = NumberFilter(field_name='price', lookup_expr='lte')
    category = CharFilter(field_name='category', lookup_expr='iexact')

    class Meta:
        model = Product
        fields = ['category', 'minPrice', 'maxPrice']

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        # safe methods allowed
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated and request.user.is_staff

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all().order_by('-createdAt')
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated & IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['name']
    ordering_fields = ['price', 'createdAt']

class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated & IsAdminOrReadOnly]
    lookup_field = 'id'
