from django.db import IntegrityError, transaction
from django.db.models import Count
from django.shortcuts import get_object_or_404
from django.utils import timezone

from rest_framework import generics, filters, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.authentication import TokenAuthentication
from rest_framework.throttling import ScopedRateThrottle

from jobpostings.models import JobPosting

from .models import JobReport
from .serializers import (
    JobReportSerializer,
    AdminJobReportSerializer
)


# =====================================
# UPDATE JOB RED FLAG
# =====================================

def update_job_red_flag(job):

    latest_report = JobReport.objects.filter(
        job=job,
        status="confirmed",
        reason__in=["fake", "money"]
    ).order_by("-created_at", "-id").first()

    if latest_report:

        job.is_flagged = True

        job.warning_reason = (
            "Safety concern confirmed by Findjober Admin: "
            f"{latest_report.get_reason_display()}."
        )

        if not job.flagged_at:
            job.flagged_at = timezone.now()

    else:

        job.is_flagged = False
        job.warning_reason = ""
        job.flagged_at = None

    job.save(
        update_fields=[
            "is_flagged",
            "warning_reason",
            "flagged_at"
        ]
    )


# =====================================
# PUBLIC - CREATE JOB REPORT
# =====================================

class JobReportCreateView(generics.CreateAPIView):

    queryset = JobReport.objects.all()

    serializer_class = JobReportSerializer

    permission_classes = [AllowAny]

    throttle_classes = [ScopedRateThrottle]

    throttle_scope = "job_report"

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        try:

            with transaction.atomic():

                report = serializer.save()

        except IntegrityError:

            return Response(
                {
                    "message": (
                        "Unable to save report. "
                        "You may have already reported this job."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Job reported successfully.",
                "report_id": report.id,
                "status": report.status
            },
            status=status.HTTP_201_CREATED
        )


# =====================================
# ADMIN - REPORT LIST
# =====================================

class AdminJobReportListView(generics.ListAPIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAdminUser]

    serializer_class = AdminJobReportSerializer

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "job__job_name",
        "job__company_name",
        "job__city_name",
        "name",
        "phone_number",
        "reason",
        "description"
    ]

    ordering_fields = [
        "created_at",
        "status"
    ]

    def get_queryset(self):

        queryset = JobReport.objects.select_related(
            "job"
        ).order_by("-created_at")

        report_status = self.request.query_params.get(
            "status"
        )

        status_mapping = {
            "accepted": "confirmed",
            "rejected": "dismissed"
        }

        report_status = status_mapping.get(
            report_status,
            report_status
        )

        if report_status and report_status != "all":

            queryset = queryset.filter(
                status=report_status
            )

        return queryset


# =====================================
# ADMIN - REPORT DETAILS
# =====================================

class AdminJobReportDetailView(
    generics.RetrieveUpdateAPIView
):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAdminUser]

    queryset = JobReport.objects.select_related("job")

    serializer_class = AdminJobReportSerializer

    http_method_names = [
        "get",
        "patch",
        "head",
        "options"
    ]

    @transaction.atomic
    def perform_update(self, serializer):

        job = get_object_or_404(
            JobPosting.objects.select_for_update(),
            pk=serializer.instance.job_id
        )

        serializer.save()

        update_job_red_flag(job)


# =====================================
# ADMIN - ACCEPT REPORT
# =====================================

class AdminJobReportAcceptView(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAdminUser]

    @transaction.atomic
    def post(self, request, pk):

        report = get_object_or_404(
            JobReport,
            pk=pk
        )

        job = get_object_or_404(
            JobPosting.objects.select_for_update(),
            pk=report.job_id
        )

        report.status = "confirmed"

        report.save(
            update_fields=["status"]
        )

        update_job_red_flag(job)

        serializer = AdminJobReportSerializer(
            report,
            context={"request": request}
        )

        return Response(
            {
                **serializer.data,

                "message": "Report accepted successfully.",

                "report_id": report.id,

                "job_id": job.id,

                "is_flagged": job.is_flagged,

                "warning_reason": job.warning_reason
            },
            status=status.HTTP_200_OK
        )


# =====================================
# ADMIN - REJECT REPORT
# =====================================

class AdminJobReportRejectView(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAdminUser]

    @transaction.atomic
    def post(self, request, pk):

        report = get_object_or_404(
            JobReport,
            pk=pk
        )

        job = get_object_or_404(
            JobPosting.objects.select_for_update(),
            pk=report.job_id
        )

        report.status = "dismissed"

        report.save(
            update_fields=["status"]
        )

        update_job_red_flag(job)

        serializer = AdminJobReportSerializer(
            report,
            context={"request": request}
        )

        return Response(
            {
                **serializer.data,

                "message": "Report rejected successfully.",

                "report_id": report.id,

                "job_id": job.id,

                "is_flagged": job.is_flagged,

                "warning_reason": job.warning_reason
            },
            status=status.HTTP_200_OK
        )


# =====================================
# ADMIN - REPORT STATISTICS
# =====================================

class AdminJobReportStatsView(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAdminUser]

    def get(self, request):

        reports = JobReport.objects.values(
            "status"
        ).annotate(
            count=Count("id")
        )

        counts = {
            item["status"]: item["count"]
            for item in reports
        }

        return Response({

            "total": sum(counts.values()),

            "pending": counts.get("pending", 0),

            "reviewing": counts.get("reviewing", 0),

            "confirmed": counts.get("confirmed", 0),

            "dismissed": counts.get("dismissed", 0),

            "accepted": counts.get("confirmed", 0),

            "rejected": counts.get("dismissed", 0)

        })