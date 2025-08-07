# tests/conftest.py
import sys
import os
import pytest
import pandas as pd
from sqlalchemy import create_engine

# Adiciona o diretório raiz do projeto ao sys.path para permitir imports
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

from src.database.models import Base
from src.config.database import get_test_db_url

@pytest.fixture(scope="session")
def test_db():
    """Banco de dados para testes"""
    engine = create_engine(get_test_db_url())
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)

@pytest.fixture
def sample_weather_data():
    """Dados meteorológicos de exemplo"""
    return pd.DataFrame({
        'temperature': [25.5, 26.2, 24.8],
        'humidity': [80.0, 75.5, 82.1],
        'precipitation': [0.0, 2.5, 1.2]
    })

# tests/test_data_collectors.py
class TestDATASUSCollector:
    def test_collect_dengue_data(self):
        """Testa coleta de dados de dengue"""
        collector = DATASUSCollector()
        data = collector.collect_arboviruses_data('dengue', 'MG', '2024-01', '2024-12')
        assert not data.empty
        assert 'casos_confirmados' in data.columns

    def test_data_validation(self):
        """Testa validação dos dados coletados"""
        # Implementar validações específicas
        pass

# tests/test_models.py
class TestMLModels:
    def test_stgcn_transformer_training(self, sample_data):
        """Testa treinamento do modelo STGCN-Transformer"""
        model = STGCNTransformer()
        model.fit(sample_data)
        predictions = model.predict(sample_data)
        assert len(predictions) > 0

    def test_prediction_accuracy(self):
        """Testa acurácia das predições"""
        # Implementar testes de acurácia
        pass

# tests/test_api_endpoints.py
class TestAPIEndpoints:
    def test_predictions_endpoint(self, client):
        """Testa endpoint de predições"""
        response = client.get('/api/predictions/3106200')  # Belo Horizonte
        assert response.status_code == 200
        assert 'predictions' in response.json()

    def test_alerts_endpoint(self, client):
        """Testa endpoint de alertas"""
        response = client.get('/api/alerts/active')
        assert response.status_code == 200