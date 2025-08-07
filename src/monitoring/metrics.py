# src/monitoring/metrics.py
import prometheus_client
from prometheus_client import Counter, Histogram, Gauge
import logging

# Métricas Prometheus
prediction_counter = Counter('predictions_total', 'Total predictions made', ['disease', 'municipality'])
prediction_latency = Histogram('prediction_duration_seconds', 'Prediction latency')
active_alerts = Gauge('active_alerts_count', 'Number of active alerts', ['risk_level'])
data_collection_errors = Counter('data_collection_errors_total', 'Data collection errors', ['source'])
model_accuracy = Gauge('model_accuracy', 'Current model accuracy', ['model_name'])

class MonitoringService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def track_prediction(self, disease, municipality):
        """Registra uma predição"""
        prediction_counter.labels(disease=disease, municipality=municipality).inc()
        
    def track_prediction_time(self, duration):
        """Registra tempo de predição"""
        prediction_latency.observe(duration)
        
    def update_alert_count(self, risk_level, count):
        """Atualiza contagem de alertas"""
        active_alerts.labels(risk_level=risk_level).set(count)
        
    def log_data_error(self, source, error):
        """Registra erro de coleta de dados"""
        data_collection_errors.labels(source=source).inc()
        self.logger.error(f"Data collection error from {source}: {error}")