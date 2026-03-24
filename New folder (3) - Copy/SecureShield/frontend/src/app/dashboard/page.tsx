'use client';

import { useState, useEffect } from 'react';
import Stats from '@/components/Stats';

interface Threat {
  _id: string;
  content: string;
  type: string;
  risk_level: string;
  risk_score: number;
  timestamp: string;
}

export default function Dashboard() {
  const [stats, setStats] = useState({
    total_scans: 0,
    high_risk: 0,
    medium_risk: 0,
    low_risk: 0,
  });
  const [threats, setThreats] = useState<Threat[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        // Fetch stats
        const statsRes = await fetch('http://localhost:8000/stats');
        const statsData = await statsRes.json();
        setStats(statsData);

        // Fetch recent threats
        const threatsRes = await fetch('http://localhost:8000/recent-threats?limit=5');
        const threatsData = await threatsRes.json();
        setThreats(threatsData);
      } catch (error) {
        console.error('Error fetching data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 5000); // Refresh every 5 seconds
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">Phish Hunter AI Dashboard</h1>
        
        {!loading && <Stats stats={stats} />}

        <div className="bg-white rounded-lg shadow-lg p-6">
          <h2 className="text-2xl font-bold mb-4">Recent High-Risk Threats</h2>
          {threats.length === 0 ? (
            <p className="text-gray-500">No threats detected yet</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-200">
                  <tr>
                    <th className="px-4 py-2 text-left">Type</th>
                    <th className="px-4 py-2 text-left">Risk Level</th>
                    <th className="px-4 py-2 text-left">Risk Score</th>
                    <th className="px-4 py-2 text-left">Time</th>
                  </tr>
                </thead>
                <tbody>
                  {threats.map((threat) => (
                    <tr key={threat._id} className="border-b hover:bg-gray-50">
                      <td className="px-4 py-2 capitalize">{threat.type}</td>
                      <td className="px-4 py-2">
                        <span className="px-3 py-1 bg-red-100 text-red-800 rounded-full text-sm">
                          {threat.risk_level}
                        </span>
                      </td>
                      <td className="px-4 py-2 font-bold">{threat.risk_score}</td>
                      <td className="px-4 py-2 text-sm text-gray-600">
                        {new Date(threat.timestamp).toLocaleString()}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
