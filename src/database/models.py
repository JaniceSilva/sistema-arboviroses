from sqlalchemy import create_engine, Column, Integer, Float, DateTime, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class EpidemiologicalData(Base):
    __tablename__ = 'epidemiological_data'
    
    id = Column(Integer, primary_key=True)
    municipality_code = Column(String(7), nullable=False)
    disease = Column(String(50), nullable=False)
    notification_date = Column(DateTime, nullable=False)
    confirmed_cases = Column(Integer, default=0)
    suspected_cases = Column(Integer, default=0)
    week = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)

class WeatherData(Base):
    __tablename__ = 'weather_data'
    
    id = Column(Integer, primary_key=True)
    station_code = Column(String(10), nullable=False)
    municipality_code = Column(String(7), nullable=False)
    date = Column(DateTime, nullable=False)
    temperature_avg = Column(Float)
    temperature_max = Column(Float)
    temperature_min = Column(Float)
    humidity = Column(Float)
    precipitation = Column(Float)
    wind_speed = Column(Float)

class Predictions(Base):
    __tablename__ = 'predictions'
    
    id = Column(Integer, primary_key=True)
    municipality_code = Column(String(7), nullable=False)
    prediction_date = Column(DateTime, nullable=False)
    target_week = Column(Integer, nullable=False)
    dengue_pred = Column(Float)
    zika_pred = Column(Float)
    chikungunya_pred = Column(Float)
    yellow_fever_pred = Column(Float)
    confidence_score = Column(Float)
    model_version = Column(String(50))

class Alerts(Base):
    __tablename__ = 'alerts'
    
    id = Column(Integer, primary_key=True)
    municipality_code = Column(String(7), nullable=False)
    alert_date = Column(DateTime, nullable=False)
    disease = Column(String(50), nullable=False)
    risk_level = Column(Integer)  # 1-4
    predicted_cases = Column(Float)
    message = Column(String(500))
    is_active = Column(Boolean, default=True)

    