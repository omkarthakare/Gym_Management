from django.db import models


class Member(models.Model):
    MEMBERSHIP_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quarterly', 'Quarterly'),
        ('Half-Yearly', 'Half-Yearly'),
        ('Annual', 'Annual'),
    ]
    TRAINER_CHOICES = [
        ('With Trainer', 'With Trainer'),
        ('Without Trainer', 'Without Trainer'),
    ]

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    membership_type = models.CharField(
        max_length=20,
        choices=MEMBERSHIP_CHOICES,
        default='Monthly',
    )
    trainer = models.CharField(
        max_length=20,
        choices=TRAINER_CHOICES,
        default='Without Trainer',
    )

    def __str__(self):
        return f"{self.name} ({self.membership_type}) ({self.trainer})"