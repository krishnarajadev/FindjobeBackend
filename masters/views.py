from datetime import datetime
from zoneinfo import ZoneInfo

from django.db.models import Count, Q
from django.db.models.deletion import ProtectedError

from rest_framework import (
    viewsets,
    filters,
    status,
    generics
)

from rest_framework.response import Response

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import (
    IsAdminUser,
    AllowAny
)

from rest_framework.parsers import (
    MultiPartParser,
    FormParser,
    JSONParser
)

from rest_framework.exceptions import ValidationError

from .models import (
    LocationMaster,
    CompanyMaster,
    JobCategoryMaster,
    ExperienceMaster,
    JobTypeMaster
)

from .serializers import (
    LocationMasterSerializer,
    CompanyMasterSerializer,
    JobCategoryMasterSerializer,
    ExperienceMasterSerializer,
    JobTypeMasterSerializer,
    PublicLocationSerializer
)


# =====================================
# COMMON MASTER VIEWSET
# =====================================

class BaseMasterViewSet(viewsets.ModelViewSet):

    # Authentication

    authentication_classes = [
        TokenAuthentication
    ]

    # Admin Permission

    permission_classes = [
        IsAdminUser
    ]

    # Image Upload and JSON Support

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser
    ]

    # Search and Ordering

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "name"
    ]

    ordering_fields = [
        "id",
        "name",
        "created_at",
        "updated_at"
    ]


    # =====================================
    # DELETE PROTECTION
    # =====================================

    def destroy(self, request, *args, **kwargs):

        instance = self.get_object()

        try:

            self.perform_destroy(instance)

        except ProtectedError:

            return Response({

                "message": (
                    "This record is already used in "
                    "another module. Deactivate it "
                    "instead of deleting it."
                )

            }, status=status.HTTP_409_CONFLICT)

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )


# =====================================
# LOCATION MASTER VIEWSET
# =====================================

class LocationMasterViewSet(BaseMasterViewSet):

    queryset = LocationMaster.objects.all()

    serializer_class = LocationMasterSerializer

    search_fields = [
        "name",
        "state",
        "country"
    ]

    ordering = [
        "name"
    ]


# =====================================
# COMPANY MASTER VIEWSET
# =====================================

class CompanyMasterViewSet(BaseMasterViewSet):

    serializer_class = CompanyMasterSerializer

    queryset = CompanyMaster.objects.select_related(
        "location"
    ).all()

    search_fields = [
        "name",
        "location__name",
        "address"
    ]

    ordering = [
        "name"
    ]


    # =====================================
    # LOCATION BASED COMPANY FILTER
    # =====================================

    def get_queryset(self):

        queryset = super().get_queryset()

        location_id = self.request.query_params.get(
            "location"
        )

        if location_id:

            if (
                not location_id.isascii() or
                not location_id.isdigit() or
                len(location_id) > 19 or
                int(location_id) > 9223372036854775807
            ):

                from rest_framework.exceptions import (
                    ValidationError
                )

                raise ValidationError({

                    "location": "Enter a valid location ID."

                })

            queryset = queryset.filter(
                location_id=int(location_id)
            )

        return queryset


# =====================================
# JOB CATEGORY MASTER VIEWSET
# =====================================

class JobCategoryMasterViewSet(BaseMasterViewSet):

    queryset = JobCategoryMaster.objects.all()

    serializer_class = JobCategoryMasterSerializer

    search_fields = [
        "name"
    ]

    ordering = [
        "name"
    ]


# =====================================
# EXPERIENCE MASTER VIEWSET
# =====================================

class ExperienceMasterViewSet(BaseMasterViewSet):

    queryset = ExperienceMaster.objects.all()

    serializer_class = ExperienceMasterSerializer

    search_fields = [
        "name"
    ]

    ordering = [
        "id"
    ]


# =====================================
# JOB TYPE MASTER VIEWSET
# =====================================

class JobTypeMasterViewSet(BaseMasterViewSet):

    queryset = JobTypeMaster.objects.all()

    serializer_class = JobTypeMasterSerializer

    search_fields = [
        "name"
    ]

    ordering = [
        "id"
    ]

# =====================================
# PUBLIC LOCATION API
# EXPLORE BY CITY
# =====================================

class PublicLocationListView(generics.ListAPIView):

    serializer_class = PublicLocationSerializer

    authentication_classes = []

    permission_classes = [
        AllowAny
    ]

    pagination_class = None

    def get_queryset(self):

        today = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).date()

        queryset = LocationMaster.objects.filter(

            is_active=True

        ).annotate(

            job_count=Count(

                "companies__jobs",

                filter=Q(

                    companies__is_active=True,

                    companies__jobs__is_active=True,

                    companies__jobs__from_date__lte=today,

                    companies__jobs__to_date__gte=today,

                    companies__jobs__job_category__is_active=True,

                    companies__jobs__job_type__is_active=True,

                    companies__jobs__experience__is_active=True

                ),

                distinct=True

            )

        ).order_by("id")

        return queryset