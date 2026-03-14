from django.urls import path
from .views import ProductCourseMappingListCreateView, ProductCourseMappingDetailView

urlpatterns = [
    path('', ProductCourseMappingListCreateView.as_view()),
    path('<int:pk>/', ProductCourseMappingDetailView.as_view()),
]