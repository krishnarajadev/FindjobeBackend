from django.db import models

from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
    FileExtensionValidator
)

from django.core.exceptions import ValidationError

from masters.models import (
    CompanyMaster,
    JobCategoryMaster,
    ExperienceMaster,
    JobTypeMaster
)


# =====================================
# IMAGE SIZE VALIDATION
# =====================================

def validate_image_size(image):

    if image.size > 2 * 1024 * 1024:

        raise ValidationError(
            "Image size must not exceed 2 MB."
        )


# =====================================
# JOB POSTING MODEL
# =====================================

class JobPosting(models.Model):

    # =====================================
    # COMPANY MASTER RELATION
    # =====================================

    company = models.ForeignKey(

        CompanyMaster,

        on_delete=models.PROTECT,

        related_name="jobs",

        null=True,

        blank=True

    )


    # =====================================
    # JOB CATEGORY MASTER
    # IT / NON-IT
    # =====================================

    job_category = models.ForeignKey(

        JobCategoryMaster,

        on_delete=models.PROTECT,

        related_name="jobs",

        null=True,

        blank=True

    )


    # =====================================
    # JOB TYPE MASTER
    # INTERNSHIP / FRESHER / EXPERIENCED
    # =====================================

    job_type = models.ForeignKey(

        JobTypeMaster,

        on_delete=models.PROTECT,

        related_name="jobs",

        null=True,

        blank=True

    )


    # =====================================
    # EXPERIENCE MASTER
    # =====================================

    experience = models.ForeignKey(

        ExperienceMaster,

        on_delete=models.PROTECT,

        related_name="jobs",

        null=True,

        blank=True

    )


    # =====================================
    # EXISTING LOCATION INFORMATION
    # =====================================

    longitude = models.DecimalField(

        max_digits=10,

        decimal_places=7,

        validators=[

            MinValueValidator(-180),

            MaxValueValidator(180)

        ]

    )


    latitude = models.DecimalField(

        max_digits=10,

        decimal_places=7,

        validators=[

            MinValueValidator(-90),

            MaxValueValidator(90)

        ]

    )


    city_name = models.CharField(

        max_length=150

    )


    city_logo = models.ImageField(

        upload_to="logos/cities/",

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


    # =====================================
    # EXISTING COMPANY INFORMATION
    # =====================================

    company_name = models.CharField(

        max_length=255

    )


    company_address = models.TextField()


    company_logo = models.ImageField(

        upload_to="logos/companies/",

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


    # =====================================
    # JOB INFORMATION
    # =====================================

    job_name = models.CharField(

        max_length=255

    )


    job_description = models.TextField(

        blank=True

    )


    job_description_link = models.URLField(

        max_length=2000,

        blank=True

    )


    job_link = models.URLField(

        max_length=2000

    )


    # =====================================
    # JOB FROM DATE
    # =====================================

    from_date = models.DateField(

        null=True,

        blank=True

    )


    # =====================================
    # JOB TO DATE
    # =====================================

    to_date = models.DateField(

        null=True,

        blank=True

    )


    # =====================================
    # JOB STATUS
    # =====================================

    is_active = models.BooleanField(

        default=True

    )


    # =====================================
    # CREATED AND UPDATED DATE
    # =====================================

    created_at = models.DateTimeField(

        auto_now_add=True

    )


    updated_at = models.DateTimeField(

        auto_now=True

    )


    # =====================================
    # MODEL CONFIGURATION
    # =====================================

    class Meta:

        ordering = ["-created_at"]

        verbose_name = "Job Posting"

        verbose_name_plural = "Job Postings"

        indexes = [

            models.Index(

                fields=[
                    "is_active",
                    "from_date",
                    "to_date"
                ],

                name="job_live_date_idx"

            )

        ]


    # =====================================
    # DATE VALIDATION
    # =====================================

    def clean(self):

        super().clean()

        if (

            self.from_date and

            self.to_date and

            self.to_date < self.from_date

        ):

            raise ValidationError({

                "to_date": (
                    "To Date must be on or "
                    "after From Date."
                )

            })


    # =====================================
    # STRING REPRESENTATION
    # =====================================

    def __str__(self):

        company_name = (

            self.company.name

            if self.company_id

            else self.company_name

        )

        return f"{company_name} - {self.job_name}"

    # =====================================
    # JOB STATUS
    # =====================================

    is_active = models.BooleanField(
        default=True
    )

    # =====================================
    # JOB RED FLAG SYSTEM
    # =====================================

    is_flagged = models.BooleanField(
        default=False
    )

    warning_reason = models.TextField(
        blank=True,
        default=""
    )

    flagged_at = models.DateTimeField(
        null=True,
        blank=True
    )