from rest_framework import serializers
from .models import CourseCertificationMapping


class CourseCertificationMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model  = CourseCertificationMapping
        fields = '__all__'

    def validate(self, data):
        course         = data.get('course')
        certification  = data.get('certification')
        is_primary     = data.get('primary_mapping', False)
        instance       = self.instance

        # Prevent duplicate pair
        qs = CourseCertificationMapping.objects.filter(course=course, certification=certification)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError("This course-certification pair already exists.")

        # Only one primary mapping per course
        if is_primary:
            primary_qs = CourseCertificationMapping.objects.filter(course=course, primary_mapping=True)
            if instance:
                primary_qs = primary_qs.exclude(pk=instance.pk)
            if primary_qs.exists():
                raise serializers.ValidationError("This course already has a primary certification mapping.")

        return data