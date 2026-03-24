'use client';

import { useState } from 'react';
import Link from 'next/link';
import Result from '@/components/Result';

interface ScanResult {
  risk_score: number;
  risk_level: string;
  explanation: string;
  suggestions: string[];
}

export default function Home() {
  const [input, setInput] = useState('');
  const [type, setType] = useState('email');
  const [result, setResult] = useState<ScanResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const scan = async () => {
    setError('');
    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ content: input, type }),
      });
      
      if (!res.ok) {
        throw new Error('Scan failed');
      }
      
      const data = await res.json();
      setResult(data);
    } catch (err) {
      setError('Error connecting to API. Make sure the backend is running on localhost:8000');
      console.error('Error:', err);
    }
    setLoading(false);
  };

  const handleReset = () => {
    setInput('');
    setResult(null);
    setError('');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <div className="bg-blue-600 text-white p-4">
        <div className="max-w-4xl mx-auto flex justify-between items-center">
          <h1 className="text-2xl font-bold">Phish Hunter AI</h1>
          <Link href="/dashboard" className="bg-white text-blue-600 px-4 py-2 rounded-lg hover:bg-gray-100 font-semibold">
            Dashboard
          </Link>
        </div>
      </div>

      {/* Main Content */}
      <div className="flex items-center justify-center p-4 py-12">
        <div className="bg-white rounded-lg shadow-2xl p-8 max-w-2xl w-full">
          <p className="text-center text-gray-600 mb-6">Protect yourself from phishing attacks in real-time</p>
          
          {error && (
            <div className="mb-4 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
              {error}
            </div>
          )}

          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">Select Type</label>
            <div className="grid grid-cols-3 gap-2">
              {['email', 'sms', 'url'].map((t) => (
                <button
                  key={t}
                  onClick={() => setType(t)}
                  className={`p-2 rounded-md font-medium transition-colors capitalize ${
                    type === t
                      ? 'bg-blue-600 text-white'
                      : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                  }`}
                >
                  {t}
                </button>
              ))}
            </div>
          </div>

          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">Content to Analyze</label>
            <textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              className="w-full p-3 border-2 border-gray-300 rounded-lg h-32 focus:border-blue-500 focus:outline-none"
              placeholder="Enter email content, SMS text, or URL to scan..."
            />
          </div>

          <div className="flex gap-3">
            <button
              onClick={scan}
              disabled={loading || !input}
              className="flex-1 bg-blue-600 text-white p-3 rounded-lg hover:bg-blue-700 disabled:bg-gray-400 font-semibold transition-colors"
            >
              {loading ? 'Scanning...' : 'Scan Now'}
            </button>
            <button
              onClick={handleReset}
              className="px-6 bg-gray-400 text-white p-3 rounded-lg hover:bg-gray-500 font-semibold transition-colors"
            >
              Clear
            </button>
          </div>

          <Result result={result} />
        </div>
      </div>

      {/* Footer */}
      <div className="text-center text-gray-600 py-6 text-sm">
        <p>Phish Hunter AI - Real-time Phishing Detection | Built with security in mind</p>
      </div>
    </div>
  );
}
