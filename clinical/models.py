from django.db import models
from patients.models import Patient
import uuid

class ClinicalRecord(models.Model):
    CONSCIOUSNESS_CHOICES = [
        ('A', 'Alert'),
        ('V', 'Voice'),
        ('P', 'Pain'),
        ('U', 'Unresponsive'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='clinical_records')
    recorded_at = models.DateTimeField(auto_now_add=True)

    # Vitals
    resp_rate = models.IntegerField(help_text="Breaths per minute", null=True, blank=True)
    spo2 = models.IntegerField(help_text="Oxygen Saturation %", null=True, blank=True)
    air_or_oxygen = models.BooleanField(default=False, verbose_name="Supplemental Oxygen")
    systolic_bp = models.IntegerField(help_text="mmHg", null=True, blank=True)
    diastolic_bp = models.IntegerField(help_text="mmHg", null=True, blank=True)
    heart_rate = models.IntegerField(help_text="Beats per minute", null=True, blank=True)
    consciousness = models.CharField(max_length=1, choices=CONSCIOUSNESS_CHOICES, default='A')
    temperature = models.DecimalField(max_digits=4, decimal_places=1, help_text="Celsius", null=True, blank=True)

    # Labs (Common markers for sepsis/risk)
    wbc_count = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="x10^9/L")
    creatinine = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="micromol/L")
    lactate = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True, help_text="mmol/L")
    
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Record for {self.patient} at {self.recorded_at}"

    class Meta:
        ordering = ['-recorded_at']
