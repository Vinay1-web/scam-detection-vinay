import React from 'react';
import { AlertCircle, CheckCircle, AlertTriangle } from 'lucide-react';

interface ScanResult {
  risk_score: number;
  risk_level: string;
  explanation: string;
  suggestions: string[];
}

interface ResultProps {
  result: ScanResult | null;
}

export default function Result({ result }: ResultProps) {
  if (!result) return null;

  const getRiskColor = () => {
    switch (result.risk_level) {
      case 'High':
        return 'border-red-500 bg-red-50';
      case 'Medium':
        return 'border-yellow-500 bg-yellow-50';
      default:
        return 'border-green-500 bg-green-50';
    }
  };

  const getRiskIcon = () => {
    switch (result.risk_level) {
      case 'High':
        return <AlertCircle className="w-8 h-8 text-red-600" />;
      case 'Medium':
        return <AlertTriangle className="w-8 h-8 text-yellow-600" />;
      default:
        return <CheckCircle className="w-8 h-8 text-green-600" />;
    }
  };

  const riskPercentage = result.risk_score;

  return (
    <div className={`mt-6 p-6 border-4 rounded-lg ${getRiskColor()}`}>
      <div className="flex items-center gap-3 mb-4">
        {getRiskIcon()}
        <h2 className="text-2xl font-bold">Scan Result</h2>
      </div>

      <div className="mb-4">
        <div className="flex justify-between mb-2">
          <span className="font-semibold">Risk Score</span>
          <span className="text-lg font-bold">{riskPercentage}/100</span>
        </div>
        <div className="w-full bg-gray-300 rounded-full h-3">
          <div
            className={`h-3 rounded-full transition-all ${
              riskPercentage < 30
                ? 'bg-green-600'
                : riskPercentage < 70
                ? 'bg-yellow-600'
                : 'bg-red-600'
            }`}
            style={{ width: `${riskPercentage}%` }}
          />
        </div>
      </div>

      <div className="mb-4">
        <h3 className="font-semibold mb-2">Risk Level</h3>
        <p className={`text-lg font-bold ${
          result.risk_level === 'High'
            ? 'text-red-600'
            : result.risk_level === 'Medium'
            ? 'text-yellow-600'
            : 'text-green-600'
        }`}>
          {result.risk_level}
        </p>
      </div>

      <div className="mb-4">
        <h3 className="font-semibold mb-2">Explanation</h3>
        <p className="text-gray-700">{result.explanation}</p>
      </div>

      <div>
        <h3 className="font-semibold mb-2">Recommendations</h3>
        <ul className="list-disc list-inside space-y-1">
          {result.suggestions.map((suggestion, index) => (
            <li key={index} className="text-gray-700">{suggestion}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}
