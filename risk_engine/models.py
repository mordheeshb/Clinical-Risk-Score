from django.db import models
from patients.models import Patient
from clinical.models import ClinicalRecord
import uuid

class RiskScore(models.Model):
    RISK_LEVEL_CHOICES = [
        ('LOW', 'Low Risk'),
        ('MEDIUM', 'Medium Risk'),
        ('HIGH', 'High Risk'),
        ('CRITICAL', 'Critical Risk'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='risk_scores')
    clinical_record = models.OneToOneField(ClinicalRecord, on_delete=models.CASCADE, related_name='risk_score')
    
    score_type = models.CharField(max_length=50, default='NEWS2')
    score_value = models.IntegerField()
    risk_level = models.CharField(max_length=20, choices=RISK_LEVEL_CHOICES)
    
    contributing_factors = models.TextField(help_text="JSON representation of score breakdown", blank=True, null=True)
    calculated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.score_type}: {self.score_value} ({self.risk_level}) for {self.patient}"
