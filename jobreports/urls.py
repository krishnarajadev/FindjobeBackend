from django.urls import path

from .views import (
    JobReportCreateView,
    AdminJobReportListView,
    AdminJobReportDetailView,
    AdminJobReportStatsView,
    AdminJobReportAcceptView,
    AdminJobReportRejectView
)


urlpatterns = [

    path(
        "jobs/report/",
        JobReportCreateView.as_view(),
        name="report-job"
    ),

    path(
        "admin/reports/",
        AdminJobReportListView.as_view(),
        name="admin-job-reports"
    ),

    path(
        "admin/reports/stats/",
        AdminJobReportStatsView.as_view(),
        name="report-stats"
    ),

    path(
        "admin/reports/<int:pk>/",
        AdminJobReportDetailView.as_view(),
        name="report-detail"
    ),

    path(
        "admin/reports/<int:pk>/accept/",
        AdminJobReportAcceptView.as_view(),
        name="report-accept"
    ),

    path(
        "admin/reports/<int:pk>/reject/",
        AdminJobReportRejectView.as_view(),
        name="report-reject"
    ),

]