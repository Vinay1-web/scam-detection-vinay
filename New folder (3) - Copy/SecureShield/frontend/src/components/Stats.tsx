import React from 'react';
import { AlertCircle, CheckCircle, Info } from 'lucide-react';

interface StatsProps {
  stats: {
    total_scans: number;
    high_risk: number;
    medium_risk: number;
    low_risk: number;
  };
}

export default function Stats({ stats }: StatsProps) {
  const statCards = [
    { label: 'Total Scans', value: stats.total_scans, color: 'bg-blue-100 text-blue-700' },
    { label: 'High Risk', value: stats.high_risk, color: 'bg-red-100 text-red-700' },
    { label: 'Medium Risk', value: stats.medium_risk, color: 'bg-yellow-100 text-yellow-700' },
    { label: 'Low Risk', value: stats.low_risk, color: 'bg-green-100 text-green-700' },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
      {statCards.map((card) => (
        <div key={card.label} className={`${card.color} p-4 rounded-lg`}>
          <div className="text-sm font-medium">{card.label}</div>
          <div className="text-2xl font-bold mt-2">{card.value}</div>
        </div>
      ))}
    </div>
  );
}
