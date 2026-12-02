from django.db import models

# Create your models here.



class ErrorLog(models.Model):

    LEVEL_CHOICES = [
        ('INFO', 'Information'),
        ('WARNING', 'Warning'),
        ('ERROR', 'Error'),
        ('CRITICAL', 'Critical'),
    ]

    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('INVESTIGATING', 'Investigating'),
        ('RESOLVED', 'Resolved'),
    ]

    title = models.CharField(max_length=200)

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='ERROR'
    )

    message = models.TextField()

    source = models.CharField(max_length=255)

    traceback = models.TextField(blank=True)

    timestamp = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='NEW'
    )

    def __str__(self):
        return self.title

