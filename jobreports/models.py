from django.db import models
from jobpostings.models import JobPosting


class JobReport(models.Model):

    REASON_CHOICES = [
        ("fake", "Fake Job"),
        ("money", "Asking for Money"),
        ("expired", "Job Expired"),
        ("link", "Invalid Link"),
        ("details", "Incorrect Details"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("reviewing", "Under Review"),
        ("confirmed", "Confirmed"),
        ("dismissed", "Dismissed"),
    ]

    job = models.ForeignKey(
        JobPosting,
        on_delete=models.CASCADE,
        related_name="reports"
    )

    name = models.CharField(max_length=100)

    phone_number = models.CharField(max_length=10)

    reason = models.CharField(
        max_length=20,
        choices=REASON_CHOICES
    )

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=["job", "phone_number"],
                name="unique_job_report_phone"
            )
        ]

    def __str__(self):

        return f"{self.job_id} - {self.reason}"