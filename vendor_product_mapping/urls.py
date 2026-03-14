from django.urls import path
from .views import VendorProductMappingListCreateView, VendorProductMappingDetailView

urlpatterns = [
    path('', VendorProductMappingListCreateView.as_view()),
    path('<int:pk>/', VendorProductMappingDetailView.as_view()),
]