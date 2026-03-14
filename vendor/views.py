from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Vendor
from .serializers import VendorSerializers


# Create your views here.

class VendorListCreateView(APIView):
    """handles Get (list) and Post (create)"""

    def get(self, request):
        vendors = Vendor.objects.filter(is_active=True)
        serializer = VendorSerializers(vendors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self,request):
        serializer = VendorSerializers(data=request.data)
        if serializer.is_valid:
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    

class VendorDetailView(APIView):
    """handles GET, PUT, PATCH, DELETE for a single vendor"""

    def get_object(self,pk):
        try:
            return Vendor.objects.get(pk=pk)
        except Vendor.DoesNotExist:
            return None

    def get(self,request,pk):
        vendor = self.get_object(pk)
        if not vendor:
            return Response({"error":"vendor not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializers(vendor)
        return Response(serializer.data)
    
    def post(self,request,pk):
        vendor = self.get_object(pk)
        if not vendor:
            return Response({"error":"vendor not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializers(vendor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self,request, pk):
        vendor = self.get_object(pk)
        if not vendor:
            return Response({"error" : "Vendor not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializers(vendor,data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def delete(self, request, pk):
        vendor = self.get_object(pk)
        if not vendor:
            return Response({"error":"vendor not found"}, status=status.HTTP_404_NOT_FOUND)
        vendor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


