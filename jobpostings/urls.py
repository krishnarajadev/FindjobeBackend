from django.urls import path

from .views import (
    JobPostingListCreateView,
    JobPostingDetailView,
    PublicJobPostingListView
)


urlpatterns = [

    # =====================================
    # ADMIN - GET ALL JOBS / CREATE JOB
    # =====================================

    path(

        "admin/jobs/",

        JobPostingListCreateView.as_view(),

        name="admin-job-list-create"

    ),


    # =====================================
    # ADMIN - GET / UPDATE / DELETE JOB
    # =====================================

    path(

        "admin/jobs/<int:pk>/",

        JobPostingDetailView.as_view(),

        name="admin-job-detail"

    ),


    # =====================================
    # PUBLIC - LIVE JOBS
    # =====================================

    path(

        "jobs/",

        PublicJobPostingListView.as_view(),

        name="public-job-list"

    ),

]