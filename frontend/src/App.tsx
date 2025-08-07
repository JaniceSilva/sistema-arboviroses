import React, { useState, useEffect } from 'react';
import { AlertTriangle, Activity, TrendingUp, MapPin, Calendar, Users } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import './App.css';

interface PredictionData {
  dengue: { current_week: number; next_week: number; risk_level: string; confidence: number };
  zika: { current_week: number; next_week: number; risk_level: string; confidence: number };
  chikungunya: { current_week: number; next_week: number; risk_level: string; confidence: number };
}

interface EpidemiologicalData {
  diseases: {
    dengue: number[];
    zika: number[];
    chikungunya: number[];
  };
  months: string[];
}

interface Alert {
  id: number;
  disease: string;
  level: string;
  message: string;
  created_at: string;
  active: boolean;
}

function App() {
  const [predictions, setPredictions] = useState<PredictionData | null>(null);
  const [epidemiologicalData, setEpidemiologicalData] = useState<EpidemiologicalData | null>(null);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      
      // Fetch predictions
      const predictionsResponse = await fetch('http://localhost:8000/api/predictions/current');
      const predictionsData = await predictionsResponse.json();
      setPredictions(predictionsData.predictions);

      // Fetch epidemiological data
      const epidemiologicalResponse = await fetch('http://localhost:8000/api/data/epidemiological');
      const epidemiologicalDataResult = await epidemiologicalResponse.json();
      setEpidemiologicalData(epidemiologicalDataResult);

      // Fetch alerts
      const alertsResponse = await fetch('http://localhost:8000/api/alerts/current');
      const alertsData = await alertsResponse.json();
      setAlerts(alertsData.alerts);
      
    } catch (error) {
      console.error('Erro ao carregar dados:', error);
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (level: string) => {
    switch (level) {
      case 'high': return 'text-red-600 bg-red-100';
      case 'medium': return 'text-yellow-600 bg-yellow-100';
      case 'low': return 'text-green-600 bg-green-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  const getAlertColor = (level: string) => {
    switch (level) {
      case 'high': return 'border-red-500 bg-red-50';
      case 'medium': return 'border-yellow-500 bg-yellow-50';
      case 'low': return 'border-green-500 bg-green-50';
      default: return 'border-gray-500 bg-gray-50';
    }
  };

  // Prepare chart data
  const chartData = epidemiologicalData ? 
    epidemiologicalData.months.map((month, index) => ({
      month,
      dengue: epidemiologicalData.diseases.dengue[index],
      zika: epidemiologicalData.diseases.zika[index],
      chikungunya: epidemiologicalData.diseases.chikungunya[index],
    })) : [];

  // Pie chart data for current predictions
  const pieData = predictions ? [
    { name: 'Dengue', value: predictions.dengue.current_week, color: '#ef4444' },
    { name: 'Zika', value: predictions.zika.current_week, color: '#f59e0b' },
    { name: 'Chikungunya', value: predictions.chikungunya.current_week, color: '#10b981' },
  ] : [];

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Carregando dados do sistema...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center">
              <Activity className="h-8 w-8 text-blue-600 mr-3" />
              <div>
                <h1 className="text-2xl font-bold text-gray-900">Sistema de Arboviroses</h1>
                <p className="text-sm text-gray-600">Teófilo Otoni/MG - Monitoramento e Predição</p>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              <div className="flex items-center text-sm text-gray-600">
                <MapPin className="h-4 w-4 mr-1" />
                Teófilo Otoni/MG
              </div>
              <div className="flex items-center text-sm text-gray-600">
                <Calendar className="h-4 w-4 mr-1" />
                {new Date().toLocaleDateString('pt-BR')}
              </div>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Alerts Section */}
        {alerts.length > 0 && (
          <div className="mb-8">
            <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
              <AlertTriangle className="h-5 w-5 mr-2 text-red-500" />
              Alertas Ativos
            </h2>
            <div className="space-y-3">
              {alerts.map((alert) => (
                <div key={alert.id} className={`p-4 rounded-lg border-l-4 ${getAlertColor(alert.level)}`}>
                  <div className="flex justify-between items-start">
                    <div>
                      <h3 className="font-medium text-gray-900 capitalize">{alert.disease}</h3>
                      <p className="text-gray-700 mt-1">{alert.message}</p>
                    </div>
                    <span className={`px-2 py-1 rounded text-xs font-medium ${getRiskColor(alert.level)}`}>
                      {alert.level.toUpperCase()}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Current Predictions Cards */}
        <div className="mb-8">
          <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
            <TrendingUp className="h-5 w-5 mr-2 text-blue-500" />
            Predições Atuais
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {predictions && Object.entries(predictions).map(([disease, data]) => (
              <div key={disease} className="bg-white rounded-lg shadow p-6">
                <div className="flex justify-between items-start mb-4">
                  <h3 className="text-lg font-medium text-gray-900 capitalize">{disease}</h3>
                  <span className={`px-2 py-1 rounded text-xs font-medium ${getRiskColor(data.risk_level)}`}>
                    {data.risk_level.toUpperCase()}
                  </span>
                </div>
                <div className="space-y-3">
                  <div className="flex justify-between">
                    <span className="text-sm text-gray-600">Semana Atual:</span>
                    <span className="font-medium">{data.current_week} casos</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-sm text-gray-600">Próxima Semana:</span>
                    <span className="font-medium">{data.next_week} casos</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-sm text-gray-600">Confiança:</span>
                    <span className="font-medium">{(data.confidence * 100).toFixed(0)}%</span>
                  </div>
                </div>
                <div className="mt-4">
                  <div className="flex justify-between text-sm mb-1">
                    <span>Tendência</span>
                    <span>{data.next_week > data.current_week ? '+' : ''}{data.next_week - data.current_week}</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div 
                      className={`h-2 rounded-full ${data.next_week > data.current_week ? 'bg-red-500' : 'bg-green-500'}`}
                      style={{ width: `${data.confidence * 100}%` }}
                    ></div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Charts Section */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
          {/* Line Chart - Historical Data */}
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Tendência Histórica (2024)</h3>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="dengue" stroke="#ef4444" strokeWidth={2} name="Dengue" />
                <Line type="monotone" dataKey="zika" stroke="#f59e0b" strokeWidth={2} name="Zika" />
                <Line type="monotone" dataKey="chikungunya" stroke="#10b981" strokeWidth={2} name="Chikungunya" />
              </LineChart>
            </ResponsiveContainer>
          </div>

          {/* Pie Chart - Current Distribution */}
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Distribuição Atual de Casos</h3>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={pieData}
                  cx="50%"
                  cy="50%"
                  outerRadius={80}
                  dataKey="value"
                  label={({ name, value }) => `${name}: ${value}`}
                >
                  {pieData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Summary Stats */}
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Resumo Estatístico</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="text-center">
              <div className="flex items-center justify-center mb-2">
                <Users className="h-8 w-8 text-blue-500" />
              </div>
              <p className="text-2xl font-bold text-gray-900">
                {predictions ? predictions.dengue.current_week + predictions.zika.current_week + predictions.chikungunya.current_week : 0}
              </p>
              <p className="text-sm text-gray-600">Total de Casos</p>
            </div>
            <div className="text-center">
              <div className="flex items-center justify-center mb-2">
                <TrendingUp className="h-8 w-8 text-green-500" />
              </div>
              <p className="text-2xl font-bold text-gray-900">
                {predictions ? Math.round(((predictions.dengue.confidence + predictions.zika.confidence + predictions.chikungunya.confidence) / 3) * 100) : 0}%
              </p>
              <p className="text-sm text-gray-600">Confiança Média</p>
            </div>
            <div className="text-center">
              <div className="flex items-center justify-center mb-2">
                <AlertTriangle className="h-8 w-8 text-yellow-500" />
              </div>
              <p className="text-2xl font-bold text-gray-900">{alerts.length}</p>
              <p className="text-sm text-gray-600">Alertas Ativos</p>
            </div>
            <div className="text-center">
              <div className="flex items-center justify-center mb-2">
                <Activity className="h-8 w-8 text-purple-500" />
              </div>
              <p className="text-2xl font-bold text-gray-900">3</p>
              <p className="text-sm text-gray-600">Doenças Monitoradas</p>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
