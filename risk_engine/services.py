import json
from .models import RiskScore
from .logic import News2Calculator

class RiskService:
    @staticmethod
    def calculate_and_save_risk(clinical_record):
        # Calculate
        calculator = News2Calculator()
        result = calculator.calculate(clinical_record)
        
        # Save RiskScore
        risk_score = RiskScore.objects.create(
            patient=clinical_record.patient,
            clinical_record=clinical_record,
            score_type='NEWS2',
            score_value=result['score'],
            risk_level=result['risk_level'],
            contributing_factors=json.dumps(result['breakdown'])
        )
        
        return risk_score
