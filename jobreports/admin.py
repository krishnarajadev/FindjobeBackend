from django.contrib import admin

from .models import JobReport


@admin.register(JobReport)
class JobReportAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "job",
        "name",
        "phone_number",
        "reason",
        "status",
        "created_at"
    )

    list_filter = (
        "status",
        "reason",
        "created_at"
    )

    search_fields = (
        "name",
        "phone_number",
        "job__job_name",
        "job__company_name"
    )

    readonly_fields = (
        "created_at",
    )

    list_select_related = (
        "job",
    )

    ordering = (
        "-created_at",
    )