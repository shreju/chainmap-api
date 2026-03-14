from rest_framework import serializers
from .models import ProductCourseMapping


class ProductCourseMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model  = ProductCourseMapping
        fields = '__all__'

    def validate(self, data):
        product    = data.get('product')
        course     = data.get('course')
        is_primary = data.get('primary_mapping', False)
        instance   = self.instance

        # Prevent duplicate pair
        qs = ProductCourseMapping.objects.filter(product=product, course=course)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError("This product-course pair already exists.")

        # Only one primary mapping per product
        if is_primary:
            primary_qs = ProductCourseMapping.objects.filter(product=product, primary_mapping=True)
            if instance:
                primary_qs = primary_qs.exclude(pk=instance.pk)
            if primary_qs.exists():
                raise serializers.ValidationError("This product already has a primary course mapping.")

        return data