from rest_framework import serializers
from .models import VendorProductMapping


class VendorProductMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model  = VendorProductMapping
        fields = '__all__'

    def validate(self, data):
        vendor     = data.get('vendor')
        product    = data.get('product')
        is_primary = data.get('primary_mapping', False)
        instance   = self.instance

        # Prevent duplicate pair
        qs = VendorProductMapping.objects.filter(vendor=vendor, product=product)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError("This vendor-product pair already exists.")

        # Only one primary mapping per vendor
        if is_primary:
            primary_qs = VendorProductMapping.objects.filter(vendor=vendor, primary_mapping=True)
            if instance:
                primary_qs = primary_qs.exclude(pk=instance.pk)
            if primary_qs.exists():
                raise serializers.ValidationError("This vendor already has a primary product mapping.")

        return data