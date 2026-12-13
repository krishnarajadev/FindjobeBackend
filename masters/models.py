from django.db import models

from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
    FileExtensionValidator
)

from django.core.exceptions import ValidationError


# =====================================
# IMAGE SIZE VALIDATION
# =====================================

def validate_image_size(image):

    if image.size > 2 * 1024 * 1024:

        raise ValidationError(
            "Image size must not exceed 2 MB."
        )


# =====================================
# LOCATION MASTER
# =====================================

class LocationMaster(models.Model):

    name = models.CharField(
        max_length=255
    )

    state = models.CharField(
        max_length=150
    )

    country = models.CharField(
        max_length=150,
        default="India"
    )

    photo = models.ImageField(

        upload_to="masters/locations/",

        null=True,

        blank=True,

        validators=[

            FileExtensionValidator(
                allowed_extensions=[
                    "png",
                    "jpg",
                    "jpeg",
                    "webp"
                ]
            ),

            validate_image_size

        ]

    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["name"]

        verbose_name = "Location Master"

        verbose_name_plural = "Location Masters"

        constraints = [

            models.UniqueConstraint(

                fields=[
                    "name",
                    "state",
                    "country"
                ],

                name="unique_master_location"

            )

        ]

    def __str__(self):

        return f"{self.name}, {self.state}"


# =====================================
# COMPANY MASTER
# =====================================

class CompanyMaster(models.Model):

    name = models.CharField(
        max_length=255
    )

    location = models.ForeignKey(

        LocationMaster,

        on_delete=models.PROTECT,

        related_name="companies"

    )

    address = models.TextField()

    latitude = models.DecimalField(

        max_digits=10,

        decimal_places=7,

        validators=[

            MinValueValidator(-90),

            MaxValueValidator(90)

        ]

    )

    longitude = models.DecimalField(

        max_digits=10,

        decimal_places=7,

        validators=[

            MinValueValidator(-180),

            MaxValueValidator(180)

        ]

    )

    logo = models.ImageField(

        upload_to="masters/companies/",

        null=True,

        blank=True,

        validators=[

            FileExtensionValidator(

                allowed_extensions=[
                    "png",
                    "jpg",
                    "jpeg",
                    "webp"
                ]

            ),

            validate_image_size

        ]

    )

    website = models.URLField(

        max_length=2000,

        blank=True

    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["name"]

        verbose_name = "Company Master"

        verbose_name_plural = "Company Masters"

        constraints = [

            models.UniqueConstraint(

                fields=[

                    "name",

                    "location",

                    "latitude",

                    "longitude"

                ],

                name="unique_company_office"

            )

        ]

    def __str__(self):

        return f"{self.name} - {self.location.name}"


# =====================================
# JOB CATEGORY MASTER
# =====================================

class JobCategoryMaster(models.Model):

    name = models.CharField(

        max_length=100,

        unique=True

    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["name"]

        verbose_name = "Job Category Master"

        verbose_name_plural = "Job Category Masters"

    def __str__(self):

        return self.name


# =====================================
# EXPERIENCE MASTER
# =====================================

class ExperienceMaster(models.Model):

    name = models.CharField(

        max_length=100,

        unique=True

    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["id"]

        verbose_name = "Experience Master"

        verbose_name_plural = "Experience Masters"

    def __str__(self):

        return self.name


# =====================================
# JOB TYPE MASTER
# =====================================

class JobTypeMaster(models.Model):

    name = models.CharField(

        max_length=100,

        unique=True

    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["id"]

        verbose_name = "Job Type Master"

        verbose_name_plural = "Job Type Masters"

    def __str__(self):

        return self.name