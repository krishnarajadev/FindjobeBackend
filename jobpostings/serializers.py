from datetime import datetime
from zoneinfo import ZoneInfo

from rest_framework import serializers

from .models import JobPosting


# =====================================
# ADMIN JOB POSTING SERIALIZER
# =====================================

class JobPostingSerializer(serializers.ModelSerializer):

    location = serializers.IntegerField(
        source="company.location_id",
        read_only=True,
        allow_null=True
    )

    city_photo = serializers.ImageField(
        source="company.location.photo",
        read_only=True,
        allow_null=True
    )

    job_category_name = serializers.CharField(
        source="job_category.name",
        read_only=True,
        allow_null=True
    )

    job_type_name = serializers.CharField(
        source="job_type.name",
        read_only=True,
        allow_null=True
    )

    experience_name = serializers.CharField(
        source="experience.name",
        read_only=True,
        allow_null=True
    )

    posted_at = serializers.SerializerMethodField()

    class Meta:

        model = JobPosting

        fields = [

            "id",

            # MASTER DETAILS

            "location",
            "company",

            # LOCATION DETAILS

            "city_name",
            "city_photo",
            "city_logo",

            # COMPANY DETAILS

            "company_name",
            "company_address",
            "company_logo",

            "latitude",
            "longitude",

            # JOB DETAILS

            "job_name",
            "job_description",
            "job_description_link",
            "job_link",

            # JOB CATEGORY

            "job_category",
            "job_category_name",

            # JOB TYPE

            "job_type",
            "job_type_name",

            # EXPERIENCE

            "experience",
            "experience_name",

            # JOB DATES

            "from_date",
            "to_date",
            "created_at",
            "updated_at",
            "posted_at",

            # JOB STATUS

            "is_active"

        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at"
        ]

        extra_kwargs = {
            "city_name": {"required": False},
            "company_name": {"required": False},
            "company_address": {"required": False},
            "latitude": {"required": False},
            "longitude": {"required": False},
        }

    def get_posted_at(self, obj):

        if not obj.created_at:
            return None

        ist = ZoneInfo("Asia/Kolkata")
        created = obj.created_at.astimezone(ist)
        now = datetime.now(ist)
        diff_days = (now.date() - created.date()).days

        if diff_days <= 0:
            return "Today"
        if diff_days == 1:
            return "1 day ago"
        return f"{diff_days} days ago"

    def validate(self, attrs):

        def get_value(field, default=None):
            return attrs.get(
                field,
                getattr(self.instance, field, default)
            )

        company = get_value("company")

        if company is not None:
            if not get_value("city_name") and company.location_id:
                attrs["city_name"] = company.location.name
            if not get_value("company_name"):
                attrs["company_name"] = company.name
            if not get_value("company_address"):
                attrs["company_address"] = company.address
            if get_value("latitude") is None:
                attrs["latitude"] = company.latitude
            if get_value("longitude") is None:
                attrs["longitude"] = company.longitude

        errors = {}

        required_fields = [
            "city_name",
            "company_name",
            "company_address",
            "latitude",
            "longitude",
        ]

        for field in required_fields:
            value = attrs.get(
                field,
                getattr(self.instance, field, None)
            )
            if value is None or (isinstance(value, str) and not value.strip()):
                errors[field] = "This field is required."

        from_date = get_value("from_date")
        to_date = get_value("to_date")

        if from_date and to_date and to_date < from_date:
            errors["to_date"] = "To Date must be on or after From Date."

        if errors:
            raise serializers.ValidationError(errors)

        return attrs


# =====================================
# PUBLIC LIVE JOB SERIALIZER
# =====================================

class PublicJobPostingSerializer(JobPostingSerializer):

    class Meta(JobPostingSerializer.Meta):

        fields = [

            "id",

            # MASTER DETAILS

            "location",
            "company",

            # LOCATION DETAILS

            "city_name",
            "city_photo",
            "city_logo",

            # COMPANY DETAILS

            "company_name",
            "company_address",
            "company_logo",

            "latitude",
            "longitude",

            # JOB DETAILS

            "job_name",
            "job_description",
            "job_description_link",
            "job_link",

            # JOB CATEGORY

            "job_category",
            "job_category_name",

            # JOB TYPE

            "job_type",
            "job_type_name",

            # EXPERIENCE

            "experience",
            "experience_name",

            # JOB DATES

            "from_date",
            "to_date",
            "created_at",
            "posted_at",

            # JOB STATUS

            "is_active"

        ]
