from rest_framework import serializers

from .models import (
    LocationMaster,
    CompanyMaster,
    JobCategoryMaster,
    ExperienceMaster,
    JobTypeMaster
)


# =====================================
# LOCATION MASTER SERIALIZER
# =====================================

class LocationMasterSerializer(
    serializers.ModelSerializer
):

    remove_photo = serializers.BooleanField(
        required=False,
        write_only=True
    )

    class Meta:

        model = LocationMaster

        fields = [
            "id",
            "name",
            "state",
            "country",
            "photo",
            "remove_photo",
            "is_active",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at"
        ]


    # LOCATION VALIDATION

    def validate(self, attrs):

        if attrs.get("remove_photo") and attrs.get("photo"):

            raise serializers.ValidationError({
                "photo": "Cannot upload and remove a photo at the same time."
            })

        return attrs


    # CREATE LOCATION

    def create(self, validated_data):

        validated_data.pop(
            "remove_photo",
            False
        )

        return super().create(validated_data)


    # UPDATE LOCATION

    def update(self, instance, validated_data):

        remove_photo = validated_data.pop(
            "remove_photo",
            False
        )

        if remove_photo:

            validated_data["photo"] = None

        return super().update(
            instance,
            validated_data
        )


# =====================================
# COMPANY MASTER SERIALIZER
# =====================================

class CompanyMasterSerializer(
    serializers.ModelSerializer
):

    location_name = serializers.CharField(
        source="location.name",
        read_only=True
    )

    location_photo = serializers.ImageField(
        source="location.photo",
        read_only=True
    )

    remove_logo = serializers.BooleanField(
        required=False,
        write_only=True
    )

    class Meta:

        model = CompanyMaster

        fields = [
            "id",

            # Company Details
            "name",

            # Location Details
            "location",
            "location_name",
            "location_photo",

            # Company Address
            "address",

            # Google Maps Coordinates
            "latitude",
            "longitude",

            # Company Logo
            "logo",
            "remove_logo",

            # Company Website
            "website",

            # Status
            "is_active",

            # Date and Time
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "location_name",
            "location_photo",
            "created_at",
            "updated_at"
        ]


    # =====================================
    # VALIDATE COMPANY LOCATION
    # =====================================

    def validate_location(self, value):

        location_changed = (
            self.instance is None or
            self.instance.location_id != value.id
        )

        if location_changed and not value.is_active:

            raise serializers.ValidationError(
                "Please select an active location."
            )

        return value


    # =====================================
    # VALIDATE COMPANY WEBSITE
    # =====================================

    def validate_website(self, value):

        if value and not value.lower().startswith(
            ("http://", "https://")
        ):

            raise serializers.ValidationError(
                "Enter a valid HTTP or HTTPS URL."
            )

        return value


    # =====================================
    # COMPANY VALIDATION
    # =====================================

    def validate(self, attrs):

        if attrs.get("remove_logo") and attrs.get("logo"):

            raise serializers.ValidationError({
                "logo": "Cannot upload and remove a logo at the same time."
            })

        return attrs


    # =====================================
    # CREATE COMPANY
    # =====================================

    def create(self, validated_data):

        validated_data.pop(
            "remove_logo",
            False
        )

        return super().create(validated_data)


    # =====================================
    # UPDATE COMPANY
    # =====================================

    def update(self, instance, validated_data):

        remove_logo = validated_data.pop(
            "remove_logo",
            False
        )

        if remove_logo:

            validated_data["logo"] = None

        return super().update(
            instance,
            validated_data
        )


# =====================================
# JOB CATEGORY MASTER SERIALIZER
# =====================================

class JobCategoryMasterSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = JobCategoryMaster

        fields = [
            "id",
            "name",
            "is_active",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at"
        ]


# =====================================
# EXPERIENCE MASTER SERIALIZER
# =====================================

class ExperienceMasterSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = ExperienceMaster

        fields = [
            "id",
            "name",
            "is_active",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at"
        ]


# =====================================
# JOB TYPE MASTER SERIALIZER
# =====================================

class JobTypeMasterSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = JobTypeMaster

        fields = [
            "id",
            "name",
            "is_active",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at"
        ]

# =====================================
# PUBLIC LOCATION SERIALIZER
# =====================================

class PublicLocationSerializer(
    serializers.ModelSerializer
):

    job_count = serializers.IntegerField(
        read_only=True
    )

    class Meta:

        model = LocationMaster

        fields = [
            "id",
            "name",
            "state",
            "country",
            "photo",
            "job_count"
        ]

# =====================================
# PUBLIC LOCATION SERIALIZER
# =====================================

class PublicLocationSerializer(serializers.ModelSerializer):

    job_count = serializers.IntegerField(
        read_only=True
    )

    class Meta:

        model = LocationMaster

        fields = [
            "id",
            "name",
            "state",
            "country",
            "photo",
            "job_count"
        ]