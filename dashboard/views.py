from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Max
from patients.models import Patient
from clinical.models import ClinicalRecord
from risk_engine.services import RiskService
from django.utils import timezone

def dashboard_home(request):
    """
    Main dashboard view highlighting high-risk patients.
    """
    patients = Patient.objects.all()
    
    # In a real app, we'd optimize this query significantly
    patient_data = []
    
    high_risk_count = 0
    critical_risk_count = 0
    
    for p in patients:
        latest_risk = p.risk_scores.order_by('-calculated_at').first()
        risk_level = latest_risk.risk_level if latest_risk else 'UNKNOWN'
        score = latest_risk.score_value if latest_risk else 0
        
        if risk_level == 'HIGH': high_risk_count += 1
        if risk_level == 'CRITICAL': critical_risk_count += 1
        
        patient_data.append({
            'patient': p,
            'risk_level': risk_level,
            'score': score,
            'last_updated': latest_risk.calculated_at if latest_risk else None
        })
    
    # Sort by risk (Critical -> High -> Medium -> Low)
    risk_order = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3, 'UNKNOWN': 4}
    patient_data.sort(key=lambda x: risk_order.get(x['risk_level'], 99))

    context = {
        'total_patients': len(patients),
        'high_risk_count': high_risk_count,
        'critical_risk_count': critical_risk_count,
        'patients': patient_data
    }
    return render(request, 'dashboard/home.html', context)

def patient_detail(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    history = patient.clinical_records.all().order_by('-recorded_at')
    
    # Prepare chart data
    dates = [rec.recorded_at.strftime('%Y-%m-%d %H:%M') for rec in history][:10][::-1]
    scores = [rec.risk_score.score_value if hasattr(rec, 'risk_score') else 0 for rec in history][:10][::-1]
    
    context = {
        'patient': patient,
        'history': history,
        'chart_dates': dates,
        'chart_scores': scores
    }
    return render(request, 'dashboard/patient_detail.html', context)

def add_vitals(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    
    if request.method == 'POST':
        # Simple form processing (in prod use Django Forms)
        record = ClinicalRecord.objects.create(
            patient=patient,
            resp_rate=request.POST.get('resp_rate'),
            spo2=request.POST.get('spo2'),
            air_or_oxygen=request.POST.get('air_or_oxygen') == 'on',
            systolic_bp=request.POST.get('systolic_bp'),
            heart_rate=request.POST.get('heart_rate'),
            consciousness=request.POST.get('consciousness'),
            temperature=request.POST.get('temperature'),
            notes=request.POST.get('notes')
        )
        
        # Calculate Risk Immediately
        RiskService.calculate_and_save_risk(record)
        
        return redirect('patient_detail', patient_id=patient.id)
        
    return render(request, 'dashboard/add_vitals.html', {'patient': patient})
