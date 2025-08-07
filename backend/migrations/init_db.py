# migrations/init_db.py
from sqlalchemy import create_engine
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models import Base  # Importe Base do módulo onde está definido
from src.config import DATABASE_CONFIG  # Importe DATABASE_CONFIG do módulo de configuração

def create_tables():
    """Cria todas as tabelas do banco"""
    engine = create_engine(DATABASE_CONFIG['url'])
    Base.metadata.create_all(engine)

def seed_initial_data():
    """Popula dados iniciais"""
    # Municípios, estações meteorológicas, etc.
    pass