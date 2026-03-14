from django.urls import path
from .views import CourseCertificationMappingListCreateView, CourseCertificationMappingDetailView

urlpatterns = [
    path('', CourseCertificationMappingListCreateView.as_view()),
    path('<int:pk>/', CourseCertificationMappingDetailView.as_view()),
]