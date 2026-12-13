from rest_framework.routers import DefaultRouter

from .views import (
    LocationMasterViewSet,
    CompanyMasterViewSet,
    JobCategoryMasterViewSet,
    ExperienceMasterViewSet,
    JobTypeMasterViewSet
)


# =====================================
# CREATE ROUTER
# =====================================

router = DefaultRouter()


# =====================================
# LOCATION MASTER
# =====================================

router.register(
    r"locations",
    LocationMasterViewSet,
    basename="location-master"
)


# =====================================
# COMPANY MASTER
# =====================================

router.register(
    r"companies",
    CompanyMasterViewSet,
    basename="company-master"
)


# =====================================
# JOB CATEGORY MASTER
# =====================================

router.register(
    r"job-categories",
    JobCategoryMasterViewSet,
    basename="job-category-master"
)


# =====================================
# EXPERIENCE MASTER
# =====================================

router.register(
    r"experiences",
    ExperienceMasterViewSet,
    basename="experience-master"
)


# =====================================
# JOB TYPE MASTER
# =====================================

router.register(
    r"job-types",
    JobTypeMasterViewSet,
    basename="job-type-master"
)


# =====================================
# URL PATTERNS
# =====================================

urlpatterns = router.urls