from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)


class WalkInDrive(models.Model):

    # Company Information

    company = models.ForeignKey(
        'masters.CompanyMaster',
        on_delete=models.PROTECT,
        related_name='walkin_drives'
    )

    job_name = models.CharField(
        max_length=255
    )

    job_category = models.ForeignKey(
        'masters.JobCategoryMaster',
        on_delete=models.PROTECT
    )

    job_type = models.ForeignKey(
        'masters.JobTypeMaster',
        on_delete=models.PROTECT
    )

    experience = models.ForeignKey(
        'masters.ExperienceMaster',
        on_delete=models.PROTECT
    )

    # Walk-in Schedule

    walkin_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    # Location Information

    location = models.ForeignKey(
        'masters.LocationMaster',
        on_delete=models.PROTECT
    )

    venue_address = models.TextField()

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

    # Application Information

    apply_link = models.URLField(
        max_length=2000,
        blank=True,
        default=''
    )

    description = models.TextField(
        max_length=1000
    )

    # Verification Information

    is_verified = models.BooleanField(
        default=False
    )

    verification_description = models.TextField(
        max_length=1000,
        blank=True,
        default=''
    )

    # Status

    is_active = models.BooleanField(
        default=True
    )

    # Automatic Timestamps

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    # Model Validation

    def clean(self):

        super().clean()

        errors = {}

        if (
            self.start_time and
            self.end_time and
            self.end_time <= self.start_time
        ):
            errors['end_time'] = (
                'End time must be after start time.'
            )

        if (
            self.is_verified and
            not self.verification_description.strip()
        ):
            errors['verification_description'] = (
                'Verification description is required '
                'when the walk-in drive is verified.'
            )

        if errors:
            raise ValidationError(errors)

    # Model Configuration

    class Meta:

        db_table = 'walkin_drives'

        ordering = [
            'walkin_date',
            'start_time',
            '-created_at'
        ]

        indexes = [

            models.Index(
                fields=['is_active', 'walkin_date']
            ),

            models.Index(
                fields=['location', 'walkin_date']
            ),

        ]

    def __str__(self):

        return f"{self.job_name} - {self.company}"