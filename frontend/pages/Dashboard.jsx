import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const navigate = useNavigate();

  const [image, setImage] = useState(null);
  const [entryScore, setEntryScore] = useState(null);
  const [exitScore, setExitScore] = useState(null);
  const [averageScore, setAverageScore] = useState(null);
  const [finalWage, setFinalWage] = useState(null);

  // PPE States
  const [presentItems, setPresentItems] = useState([]);
  const [missingItems, setMissingItems] = useState([]);
  const [violations, setViolations] = useState([]);
  const [environment, setEnvironment] = useState([]);

  const token = localStorage.getItem("token");

  // Logout
  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/");
  };

  // Check-in
  const handleCheckin = async () => {
    if (!image) return alert("Please upload an image");

    const formData = new FormData();
    formData.append("image", image);

    const res = await fetch("http://127.0.0.1:5000/checkin", {
      method: "POST",
      headers: { Authorization: `Bearer ${token}` },
      body: formData
    });

    const data = await res.json();

    setEntryScore(data.entry_score);

    // PPE Breakdown
    setPresentItems(data.present_items || []);
    setMissingItems(data.missing_items || []);
    setViolations(data.violations || []);
    setEnvironment(data.environment || []);
  };

  // Check-out
  const handleCheckout = async () => {
    if (!image) return alert("Please upload an image");

    const formData = new FormData();
    formData.append("image", image);

    const res = await fetch("http://127.0.0.1:5000/checkout", {
      method: "POST",
      headers: { Authorization: `Bearer ${token}` },
      body: formData
    });

    const data = await res.json();

    setExitScore(data.exit_score);
    setAverageScore(data.average_score);
    setFinalWage(data.final_wage);
  };

  // Send Report Email
  const handleSendReport = async () => {
    const email = prompt("Enter email to send the report:");

    if (!email) return;

    const res = await fetch("http://127.0.0.1:5000/send_report", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ email })
    });

    const data = await res.json();
    alert(data.message || data.error);
  };

  return (
    <div className="min-h-screen bg-[#0b0f14] text-gray-200 px-8 py-6">

      {/* Header */}
      <div className="flex justify-between items-center mb-10">
        <h1 className="text-3xl font-bold">Worker Safety Dashboard</h1>

        <button
          onClick={handleLogout}
          className="px-5 py-2 bg-[#111827] border border-gray-700 rounded-lg hover:border-red-500 transition"
        >
          Logout
        </button>
      </div>

      {/* Actions */}
      <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 mb-10">
        <h2 className="text-xl font-semibold mb-4">Actions</h2>

        <input
          type="file"
          accept="image/*"
          onChange={(e) => setImage(e.target.files[0])}
          className="block mb-6 text-gray-300"
        />

        <div className="flex gap-4">
          <button
            onClick={handleCheckin}
            className="px-6 py-2 bg-blue-600 hover:bg-blue-700 rounded-lg transition"
          >
            Check In
          </button>

          <button
            onClick={handleCheckout}
            className="px-6 py-2 bg-red-600 hover:bg-red-700 rounded-lg transition"
          >
            Check Out
          </button>

          {/* Email Report Button */}
          <button
            onClick={handleSendReport}
            className="px-6 py-2 bg-purple-600 hover:bg-purple-700 rounded-lg transition"
          >
            Email Report
          </button>
        </div>
      </div>

      {/* Scores */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-10">
        <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 text-center">
          <p className="text-gray-400 mb-2">Entry Score</p>
          <p className="text-3xl font-bold">{entryScore ?? "-"}</p>
        </div>

        <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 text-center">
          <p className="text-gray-400 mb-2">Exit Score</p>
          <p className="text-3xl font-bold">{exitScore ?? "-"}</p>
        </div>

        <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 text-center">
          <p className="text-gray-400 mb-2">Average Score</p>
          <p className="text-3xl font-bold">{averageScore ?? "-"}</p>
        </div>
      </div>

      {/* Final Wage */}
      {finalWage !== null && (
        <div className="bg-[#052e16] border border-green-700 rounded-xl p-6 mb-10 text-center">
          <h2 className="text-xl font-semibold mb-2">Final Wage</h2>
          <p className="text-4xl font-bold text-green-400">₹{finalWage}</p>
        </div>
      )}

      {/* PPE Breakdown */}
      <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 mb-10">
        <h2 className="text-xl font-semibold mb-4">PPE Breakdown</h2>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

          <div>
            <h3 className="text-lg font-semibold text-green-400 mb-2">✔ Present</h3>
            {presentItems.length === 0 ? (
              <p className="text-gray-500">No PPE detected</p>
            ) : (
              presentItems.map((item, idx) => (
                <p key={idx} className="text-gray-300">✔ {item}</p>
              ))
            )}
          </div>

          <div>
            <h3 className="text-lg font-semibold text-red-400 mb-2">✘ Missing</h3>
            {missingItems.length === 0 ? (
              <p className="text-gray-500">No items missing</p>
            ) : (
              missingItems.map((item, idx) => (
                <p key={idx} className="text-red-300">✘ {item}</p>
              ))
            )}
          </div>

          <div>
            <h3 className="text-lg font-semibold text-yellow-400 mb-2">⚠ Violations</h3>
            {violations.length === 0 ? (
              <p className="text-gray-500">No violations</p>
            ) : (
              violations.map((item, idx) => (
                <p key={idx} className="text-yellow-300">⚠ {item}</p>
              ))
            )}
          </div>

          <div>
            <h3 className="text-lg font-semibold text-blue-400 mb-2">Environment</h3>
            {environment.length === 0 ? (
              <p className="text-gray-500">No environment objects</p>
            ) : (
              environment.map((item, idx) => (
                <p key={idx} className="text-blue-300">• {item}</p>
              ))
            )}
          </div>

        </div>
      </div>

    </div>
  );
}
