# Sistema de Vigilância de Arboviroses - Teófilo Otoni

Sistema integrado para predição e monitoramento de casos de dengue, zika, chikungunya e febre amarela, utilizando dados reais das APIs governamentais brasileiras.

## ?? Início Rápido

### Executar Sistema
```powershell
.\start.ps1
```

### URLs do Sistema
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Documentação API**: http://localhost:8000/docs

## ??? Estrutura do Projeto

- **backend/**: API Python com FastAPI
- **frontend/**: Interface React com TypeScript
- **data/**: Dados coletados e processados
- **models/**: Modelos de Machine Learning treinados
- **reports/**: Relatórios gerados

## ?? APIs Integradas

- **DATASUS**: Dados hospitalares
- **SINAN**: Notificações compulsórias  
- **INMET**: Dados meteorológicos
- **IBGE**: Informações demográficas

## ?? Modelos de ML

- LSTM Neural Networks
- Facebook Prophet
- Random Forest
- ARIMA
- Transformer Networks

## ?? Funcionalidades

? Coleta de dados reais das APIs governamentais  
? Predição de surtos com ML/DL  
? Sistema de alertas inteligente  
? Visualizações interativas  
? Relatórios automatizados  
? Monitoramento em tempo real  

---

**Desenvolvido para a Vigilância Epidemiológica de Teófilo Otoni, MG**
