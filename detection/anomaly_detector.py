class AnomalyDetector:
    def __init__(self, thresholds):
        self.minC = thresholds["alert_multiplier"]
        self.maxC = thresholds["error_multiplier"]
        self.T = thresholds["duration"]
        self.interval = thresholds["interval"]

    def detect_events(self, residuals):
        alerts, errors = [], []
        count = 0
        for i, r in enumerate(residuals):
            if abs(r) >= self.maxC:
                count += 1
                if count * self.interval >= self.T:
                    errors.append((i - count, i))
            elif abs(r) >= self.minC:
                count += 1
                if count * self.interval >= self.T:
                    alerts.append((i - count, i))
            else:
                count = 0
        return alerts, errors