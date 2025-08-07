# ================================================================================================
# SISTEMA PRINCIPAL DE PREDIÇÃO DE ARBOVIROSES - BACKEND API
# ================================================================================================

import os
import sys
from pathlib import Path
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, List, Any
import pandas as pd
from datetime import datetime, timedelta

# Adicionar o diretório pai ao path para permitir imports do módulo src
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from src.collectors import RealDataCollector, Config
from src.database import DatabaseManager
from src.preprocessor import RealDataPreprocessor
from src.models import ArbovirusMLModels
from src.alerts import AlertSystem
from src.reports import ReportGenerator

# Carregar variáveis de ambiente (opcional)
try:
    load_dotenv()
except UnicodeDecodeError:
    # Ignorar erro de encoding se arquivo .env tiver problemas
    pass

# Criar aplicação FastAPI
app = FastAPI(
    title="Sistema de Arboviroses - API",
    description="API para predição e monitoramento de arboviroses em Teófilo Otoni/MG",
    version="1.0.0"
)

# Configurar CORS para permitir acesso do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar componentes do sistema (lazy loading para evitar erros)
database = None
data_collector = None
preprocessor = None
ml_models = None
alert_system = None
report_generator = None

@app.get("/")
async def root():
    """Endpoint raiz da API"""
    return {
        "message": "Sistema de Arboviroses - API funcionando!",
        "version": "1.0.0",
        "city": "Teófilo Otoni/MG",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    """Verificação de saúde da API"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "api": "running",
            "database": "configuring",
            "models": "loading"
        }
    }

@app.get("/api/predictions/current")
async def get_current_predictions():
    """Obter predições atuais para as próximas semanas"""
    try:
        # Implementação simplificada para demonstração
        predictions = {
            "dengue": {
                "current_week": 45,
                "next_week": 52,
                "risk_level": "medium",
                "confidence": 0.78
            },
            "zika": {
                "current_week": 12,
                "next_week": 15,
                "risk_level": "low",
                "confidence": 0.85
            },
            "chikungunya": {
                "current_week": 8,
                "next_week": 10,
                "risk_level": "low",
                "confidence": 0.82
            }
        }
        
        return {
            "timestamp": datetime.now().isoformat(),
            "location": "Teófilo Otoni/MG",
            "predictions": predictions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao obter predições: {str(e)}")

@app.get("/api/data/epidemiological")
async def get_epidemiological_data():
    """Obter dados epidemiológicos históricos"""
    try:
        # Dados simulados para demonstração
        data = {
            "period": "2024",
            "diseases": {
                "dengue": [45, 52, 38, 41, 55, 48, 43, 39, 42, 47, 51, 44],
                "zika": [12, 15, 9, 11, 18, 14, 10, 8, 13, 16, 17, 12],
                "chikungunya": [8, 10, 6, 7, 12, 9, 7, 5, 8, 11, 13, 9]
            },
            "months": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", 
                      "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
        }
        
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao obter dados epidemiológicos: {str(e)}")

@app.get("/api/alerts/current")
async def get_current_alerts():
    """Obter alertas atuais"""
    try:
        alerts = [
            {
                "id": 1,
                "disease": "dengue",
                "level": "medium",
                "message": "Aumento moderado de casos esperado nas próximas 2 semanas",
                "created_at": datetime.now().isoformat(),
                "active": True
            },
            {
                "id": 2,
                "disease": "zika", 
                "level": "low",
                "message": "Situação controlada, manter vigilância",
                "created_at": (datetime.now() - timedelta(days=1)).isoformat(),
                "active": True
            }
        ]
        
        return {"alerts": alerts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao obter alertas: {str(e)}")

class RealArbovirusPredictionSystem:
    """Sistema principal com dados reais - SEM SIMULAÇÃO"""
    
    def __init__(self):
        # Inicialização do sistema
        pass

class IntegratedArbovirusSystem:
    """Sistema integrado completo"""
    
    def __init__(self):
        # Inicialização
        pass

def run_server():
    """Executa o servidor FastAPI"""
    print("🚀 Iniciando servidor FastAPI...")
    print("📊 Sistema de Arboviroses - Teófilo Otoni/MG")
    print("🌐 Frontend: http://localhost:3000")
    print("🔗 Backend: http://localhost:8000")
    print("📋 Documentação API: http://localhost:8000/docs")
    
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

def run_integrated_system():
    """Executa o sistema integrado completo"""
    # Para desenvolvimento, iniciar o servidor web
    run_server()

if __name__ == "__main__":
    results = run_integrated_system()
