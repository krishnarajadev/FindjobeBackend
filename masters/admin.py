from django.contrib import admin

from .models import (
    LocationMaster,
    CompanyMaster,
    JobCategoryMaster,
    ExperienceMaster,
    JobTypeMaster
)


# =====================================
# LOCATION MASTER ADMIN
# =====================================

@admin.register(LocationMaster)
class LocationMasterAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "state",
        "country",
        "is_active",
        "created_at"
    )

    search_fields = (
        "name",
        "state",
        "country"
    )

    list_filter = (
        "is_active",
        "state",
        "country"
    )

    list_editable = (
        "is_active",
    )

    ordering = (
        "name",
    )

    readonly_fields = (
        "created_at",
        "updated_at"
    )

    list_per_page = 25


# =====================================
# COMPANY MASTER ADMIN
# =====================================

@admin.register(CompanyMaster)
class CompanyMasterAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "location",
        "latitude",
        "longitude",
        "is_active",
        "created_at"
    )

    search_fields = (
        "name",
        "location__name",
        "address"
    )

    list_filter = (
        "location",
        "is_active"
    )

    list_editable = (
        "is_active",
    )

    autocomplete_fields = (
        "location",
    )

    list_select_related = (
        "location",
    )

    ordering = (
        "name",
    )

    readonly_fields = (
        "created_at",
        "updated_at"
    )

    list_per_page = 25


# =====================================
# JOB CATEGORY MASTER ADMIN
# =====================================

@admin.register(JobCategoryMaster)
class JobCategoryMasterAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "is_active",
        "created_at"
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "is_active",
    )

    list_editable = (
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "updated_at"
    )


# =====================================
# EXPERIENCE MASTER ADMIN
# =====================================

@admin.register(ExperienceMaster)
class ExperienceMasterAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "is_active",
        "created_at"
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "is_active",
    )

    list_editable = (
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "updated_at"
    )

    ordering = (
        "id",
    )


# =====================================
# JOB TYPE MASTER ADMIN
# =====================================

@admin.register(JobTypeMaster)
class JobTypeMasterAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "is_active",
        "created_at"
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "is_active",
    )

    list_editable = (
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "updated_at"
    )

    ordering = (
        "id",
    )