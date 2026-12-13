from rest_framework import serializers
from .models import WalkInDrive


class WalkInDriveSerializer(serializers.ModelSerializer):

    company_name = serializers.CharField(
        source='company.name',
        read_only=True
    )

    city_name = serializers.CharField(
        source='location.name',
        read_only=True
    )

    company_logo = serializers.ImageField(
        source='company.logo',
        read_only=True
    )

    job_category_name = serializers.CharField(
        source='job_category.name',
        read_only=True
    )

    job_type_name = serializers.CharField(
        source='job_type.name',
        read_only=True
    )

    experience_name = serializers.CharField(
        source='experience.name',
        read_only=True
    )

    class Meta:

        model = WalkInDrive

        fields = [
            'id',

            'company',
            'company_name',
            'company_logo',

            'job_name',

            'job_category',
            'job_category_name',

            'job_type',
            'job_type_name',

            'experience',
            'experience_name',

            'walkin_date',
            'start_time',
            'end_time',

            'location',
            'city_name',

            'venue_address',
            'latitude',
            'longitude',

            'apply_link',
            'description',

            'is_verified',
            'verification_description',

            'is_active',

            'created_at',
            'updated_at',


        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

    def validate(self, attrs):

        def get_value(field, default=None):

            return attrs.get(
                field,
                getattr(self.instance, field, default)
            )

        start_time = get_value('start_time')
        end_time = get_value('end_time')

        is_verified = get_value('is_verified', False)

        verification_description = get_value(
            'verification_description', ''
        )

        errors = {}

        # Walk-in time validation

        if start_time and end_time:

            if end_time <= start_time:

                errors['end_time'] = (
                    'End time must be after start time.'
                )

        # Verification validation

        if is_verified:

            if not verification_description.strip():

                errors['verification_description'] = (
                    'Verification description is required.'
                )

        # Clear verification description when disabled

        if not is_verified:

            attrs['verification_description'] = ''

        if errors:

            raise serializers.ValidationError(errors)

        return attrs