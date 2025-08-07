# Alertas e Notificações
import smtplib
import requests
from email.mime.text import MIMEText
from datetime import datetime

class AlertManager:
    def __init__(self):
        self.email_config = get_email_config()
        self.slack_webhook = get_slack_webhook()
        self.alert_rules = load_alert_rules()
    
    def evaluate_system_health(self):
        """Avalia saúde do sistema e dispara alertas"""
        health_status = HealthCheckService().run_all_checks()
        
        for service, status in health_status.items():
            if status['status'] == 'error':
                self.send_critical_alert(service, status['message'])
    
    def send_critical_alert(self, service, message):
        """Envia alerta crítico"""
        alert_message = f"""
        🚨 ALERTA CRÍTICO - Sistema Arboviroses
        
        Serviço: {service}
        Status: FALHA
        Mensagem: {message}
        Timestamp: {datetime.now()}
        
        Ação necessária imediata.
        """
        
        # Email
        self._send_email_alert(alert_message)
        
        # Slack
        self._send_slack_alert(alert_message)
    
    def _send_email_alert(self, message):
        """Envia alerta por email"""
        msg = MIMEText(message)
        msg['Subject'] = 'ALERTA CRÍTICO - Sistema Arboviroses'
        msg['From'] = self.email_config['from']
        msg['To'] = ', '.join(self.email_config['to'])
        
        with smtplib.SMTP(self.email_config['server']) as server:
            server.send_message(msg)
    
    def _send_slack_alert(self, message):
        """Envia alerta para Slack"""
        payload = {'text': message}
        requests.post(self.slack_webhook, json=payload)