from clinical.models import ClinicalRecord

class News2Calculator:
    """
    National Early Warning Score 2 (NEWS2) Calculator.
    """
    
    def calculate(self, record: ClinicalRecord):
        score = 0
        breakdown = {}

        # 1. Respiratory Rate
        rr_score = self._score_resp_rate(record.resp_rate)
        score += rr_score
        breakdown['resp_rate'] = rr_score

        # 2. Oxygen Saturation (SpO2)
        # Note: NEWS2 has two scales for SpO2 (Scale 1 and Scale 2). 
        # For simplicity in this v1, we default to Scale 1 unless COPD is indicated (not yet in model).
        spo2_score = self._score_spo2_scale1(record.spo2)
        score += spo2_score
        breakdown['spo2'] = spo2_score

        # 3. Air or Oxygen
        air_o2_score = 2 if record.air_or_oxygen else 0
        score += air_o2_score
        breakdown['air_or_oxygen'] = air_o2_score

        # 4. Systolic Blood Pressure
        sbp_score = self._score_systolic_bp(record.systolic_bp)
        score += sbp_score
        breakdown['systolic_bp'] = sbp_score

        # 5. Pulse (Heart Rate)
        hr_score = self._score_heart_rate(record.heart_rate)
        score += hr_score
        breakdown['heart_rate'] = hr_score

        # 6. Consciousness
        # Alert = 0, CVPU = 3
        cons_score = 0 if record.consciousness == 'A' else 3
        score += cons_score
        breakdown['consciousness'] = cons_score

        # 7. Temperature
        temp_score = self._score_temperature(record.temperature)
        score += temp_score
        breakdown['temperature'] = temp_score

        return {
            'score': score,
            'risk_level': self._get_risk_level(score),
            'breakdown': breakdown
        }

    def _score_resp_rate(self, val):
        if val is None: return 0
        if val <= 8: return 3
        if 9 <= val <= 11: return 1
        if 12 <= val <= 20: return 0
        if 21 <= val <= 24: return 2
        return 3

    def _score_spo2_scale1(self, val):
        if val is None: return 0
        if val <= 91: return 3
        if 92 <= val <= 93: return 2
        if 94 <= val <= 95: return 1
        return 0

    def _score_systolic_bp(self, val):
        if val is None: return 0
        if val <= 90: return 3
        if 91 <= val <= 100: return 2
        if 101 <= val <= 110: return 1
        if 111 <= val <= 219: return 0
        return 3

    def _score_heart_rate(self, val):
        if val is None: return 0
        if val <= 40: return 3
        if 41 <= val <= 50: return 1
        if 51 <= val <= 90: return 0
        if 91 <= val <= 110: return 1
        if 111 <= val <= 130: return 2
        return 3

    def _score_temperature(self, val):
        if val is None: return 0
        val = float(val)
        if val <= 35.0: return 3
        if 35.1 <= val <= 36.0: return 1
        if 36.1 <= val <= 38.0: return 0
        if 38.1 <= val <= 39.0: return 1
        return 2

    def _get_risk_level(self, score):
        if score >= 7: return 'CRITICAL' # Aggregate 7+ or RED score in one parameter (simplified here to aggregate)
        if score >= 5: return 'HIGH'
        if score >= 1: return 'MEDIUM'
        return 'LOW'
