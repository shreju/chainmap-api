from rest_framework import serializers
from .models import Vendor

class VendorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = '__all__'
    
    def validate_code(self, value):
        instance = self.instance
        qs = Vendor.objects.filter(code=value)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError("A vendor with this code already exists")
        
        return value
    