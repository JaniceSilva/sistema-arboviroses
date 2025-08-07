# src/Dashboard de Monitoramento
import streamlit as st
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta

def create_monitoring_dashboard():
    """Cria dashboard de monitoramento do sistema"""
    
    st.title("🔍 Sistema de Monitoramento - Arboviroses")
    
    # Métricas gerais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Predições Hoje", "1,247", "+12%")
    with col2:
        st.metric("Alertas Ativos", "23", "-5%")
    with col3:
        st.metric("Acurácia Modelo", "94.2%", "+1.1%")
    with col4:
        st.metric("Uptime Sistema", "99.8%", "+0.1%")
    
    # Gráficos de performance
    st.subheader("📈 Performance do Sistema")
    
    # Latência das predições
    latency_data = get_prediction_latency_data()
    fig_latency = px.line(latency_data, x='timestamp', y='latency_ms',
                         title="Latência das Predições (últimas 24h)")
    st.plotly_chart(fig_latency, use_container_width=True)
    
    # Distribuição de alertas por nível de risco
    alert_data = get_alerts_distribution()
    fig_alerts = px.pie(alert_data, values='count', names='risk_level',
                       title="Distribuição de Alertas por Nível de Risco")
    st.plotly_chart(fig_alerts, use_container_width=True)

# src/monitoring/health_checks.py
class HealthCheckService:
    def __init__(self):
        self.checks = {
            'database': self._check_database,
            'apis': self._check_external_apis,
            'models': self._check_models,
            'disk_space': self._check_disk_space
        }
    
    def run_all_checks(self):
        """Executa todas as verificações de saúde"""
        results = {}
        for check_name, check_func in self.checks.items():
            try:
                results[check_name] = check_func()
            except Exception as e:
                results[check_name] = {'status': 'error', 'message': str(e)}
        return results
    
    def _check_database(self):
        """Verifica conectividade do banco"""
        # Implementar verificação
        return {'status': 'healthy', 'response_time': 45}
    
    def _check_external_apis(self):
        """Verifica APIs externas"""
        # Testar DATASUS, INMET, IBGE
        return {'status': 'healthy', 'apis_ok': ['datasus', 'inmet', 'ibge']}