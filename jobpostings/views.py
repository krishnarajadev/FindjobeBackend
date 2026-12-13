
from datetime import datetime
from zoneinfo import ZoneInfo

from django.db.models import Q

# NEW - CACHE IMPORTS
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from rest_framework import generics, filters

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import IsAdminUser, AllowAny

from rest_framework.parsers import (
    MultiPartParser,
    FormParser,
    JSONParser
)

from rest_framework.exceptions import ValidationError

from .models import JobPosting

from .serializers import (
    JobPostingSerializer,
    PublicJobPostingSerializer
)


# =====================================
# COMMON JOB QUERYSET
# =====================================

def get_job_queryset():

    return JobPosting.objects.select_related(
        "company",
        "company__location",
        "job_category",
        "job_type",
        "experience"
    )


# =====================================
# ADMIN - LIST AND CREATE JOBS
# =====================================

class JobPostingListCreateView(
    generics.ListCreateAPIView
):

    serializer_class = JobPostingSerializer

    authentication_classes = [
        TokenAuthentication
    ]

    permission_classes = [
        IsAdminUser
    ]

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser
    ]

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "job_name",
        "company_name",
        "city_name",
        "company__name",
        "company__location__name",
        "job_category__name",
        "job_type__name",
        "experience__name"
    ]

    ordering_fields = [
        "id",
        "job_name",
        "created_at",
        "updated_at",
        "from_date",
        "to_date"
    ]

    ordering = [
        "-created_at"
    ]

    def get_queryset(self):

        return get_job_queryset().all()


# =====================================
# ADMIN - UPDATE AND DELETE JOB
# =====================================

class JobPostingDetailView(
    generics.RetrieveUpdateDestroyAPIView
):

    serializer_class = JobPostingSerializer

    authentication_classes = [
        TokenAuthentication
    ]

    permission_classes = [
        IsAdminUser
    ]

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser
    ]

    def get_queryset(self):

        return get_job_queryset().all()


# =====================================
# PUBLIC - LIVE JOBS
# CACHE ENABLED - 60 SECONDS
# =====================================

@method_decorator(
    cache_page(60),
    name="dispatch"
)
class PublicJobPostingListView(
    generics.ListAPIView
):

    serializer_class = PublicJobPostingSerializer

    authentication_classes = []

    permission_classes = [
        AllowAny
    ]

    filter_backends = [
        filters.SearchFilter
    ]

    search_fields = [
        "job_name",
        "job_description",
        "company__name",
        "company__location__name",
        "job_category__name",
        "job_type__name",
        "experience__name"
    ]


    # =====================================
    # VALIDATE FILTER ID
    # =====================================

    def validate_filter_id(self, field, value):

        if (
            not value.isascii() or
            not value.isdigit() or
            len(value) > 19 or
            int(value) <= 0 or
            int(value) > 9223372036854775807
        ):

            raise ValidationError({
                field: "Enter a valid ID."
            })

        return int(value)


    # =====================================
    # GET LIVE JOBS
    # =====================================

    def get_queryset(self):

        today = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).date()


        # ACTIVE JOBS

        queryset = get_job_queryset().filter(
            is_active=True,
            from_date__lte=today,
            to_date__gte=today,
            company__is_active=True,
            company__location__is_active=True

        ).filter(

            Q(job_category__isnull=True) |
            Q(job_category__is_active=True),

            Q(job_type__isnull=True) |
            Q(job_type__is_active=True),

            Q(experience__isnull=True) |
            Q(experience__is_active=True)
        )


        # PUBLIC FILTERS

        filter_fields = {
            "location": "company__location_id",
            "company": "company_id",
            "job_category": "job_category_id",
            "job_type": "job_type_id",
            "experience": "experience_id"
        }

        for parameter, model_field in filter_fields.items():

            value = self.request.query_params.get(
                parameter
            )

            if value:

                valid_id = self.validate_filter_id(
                    parameter,
                    value
                )

                queryset = queryset.filter(
                    **{model_field: valid_id}
                )


        # CITY NAME FILTER

        city = self.request.query_params.get("city")

        if city:

            queryset = queryset.filter(
                company__location__name__iexact=city
            )


        # RETURN LIVE JOBS

        return queryset.order_by(
            "-created_at",
            "-id"
        )
