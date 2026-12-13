from rest_framework import serializers

from .models import JobReport


# =====================================
# PUBLIC REPORT SERIALIZER
# =====================================

class JobReportSerializer(serializers.ModelSerializer):

    class Meta:

        model = JobReport

        fields = [
            "id",
            "job",
            "name",
            "phone_number",
            "reason",
            "description",
            "created_at"
        ]

        read_only_fields = [
            "id",
            "created_at"
        ]

    def validate_name(self, value):

        value = value.strip()

        if len(value) < 2:

            raise serializers.ValidationError(
                "Please enter a valid name."
            )

        return value

    def validate_phone_number(self, value):

        value = value.strip()

        if (
            len(value) != 10
            or not value.isascii()
            or not value.isdigit()
            or value[0] not in "6789"
        ):

            raise serializers.ValidationError(
                "Enter a valid 10-digit mobile number."
            )

        return value

    def validate(self, attrs):

        if JobReport.objects.filter(
            job=attrs["job"],
            phone_number=attrs["phone_number"]
        ).exists():

            raise serializers.ValidationError(
                "You have already reported this job."
            )

        return attrs


# =====================================
# ADMIN REPORT SERIALIZER
# =====================================

class AdminJobReportSerializer(
    serializers.ModelSerializer
):

    job_name = serializers.CharField(
        source="job.job_name",
        read_only=True
    )

    company_name = serializers.CharField(
        source="job.company_name",
        read_only=True
    )

    city_name = serializers.CharField(
        source="job.city_name",
        read_only=True
    )

    reporter_name = serializers.CharField(
        source="name",
        read_only=True
    )

    reporter_phone = serializers.CharField(
        source="phone_number",
        read_only=True
    )

    details = serializers.CharField(
        source="description",
        read_only=True
    )

    reason_label = serializers.CharField(
        source="get_reason_display",
        read_only=True
    )

    status_label = serializers.CharField(
        source="get_status_display",
        read_only=True
    )

    class Meta:

        model = JobReport

        fields = [
            "id",
            "job",
            "job_name",
            "company_name",
            "city_name",
            "name",
            "phone_number",
            "reporter_name",
            "reporter_phone",
            "reason",
            "reason_label",
            "description",
            "details",
            "status",
            "status_label",
            "created_at"
        ]

        read_only_fields = [
            "id",
            "job",
            "name",
            "phone_number",
            "reason",
            "description",
            "created_at",
            "is_flagged",
"warning_reason",
"flagged_at",
        ]