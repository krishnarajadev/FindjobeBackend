from django.contrib import admin

from django.urls import path, include

from django.conf import settings

from django.conf.urls.static import static

from masters.views import PublicLocationListView


urlpatterns = [

    # DJANGO ADMIN

    path(
        "admin/",
        admin.site.urls
    ),

    # ADMIN LOGIN

    path(
        "api/admin/",
        include("adminlogin.urls")
    ),

    # MASTERS API

    path(
        "api/admin/masters/",
        include("masters.urls")
    ),

    # PUBLIC LOCATIONS API

    path(
        "api/locations/",
        PublicLocationListView.as_view(),
        name="public-locations"
    ),

    # JOB POSTING API

    path(
        "api/",
        include("jobpostings.urls")
    ),

    # WALKIN DRIVE POSTING API

    path(
        "api/",
        include("walkindrivepostings.urls")
    ),
    path('api/', include('jobreports.urls')),

]


# =====================================
# MEDIA FILES
# =====================================

if settings.DEBUG:

    urlpatterns += static(

        settings.MEDIA_URL,

        document_root=settings.MEDIA_ROOT

    )