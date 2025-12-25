import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const navigate = useNavigate();

  const [image, setImage] = useState(null);
  const [entryScore, setEntryScore] = useState(null);
  const [exitScore, setExitScore] = useState(null);
  const [averageScore, setAverageScore] = useState(null);
  const [finalWage, setFinalWage] = useState(null);

  const token = localStorage.getItem("token");

  // Logout
  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/");
  };

  // Check-in
  const handleCheckin = async () => {
    if (!image) {
      alert("Please upload an image");
      return;
    }

    const formData = new FormData();
    formData.append("image", image);

    const res = await fetch("http://127.0.0.1:5000/checkin", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`
      },
      body: formData
    });

    const data = await res.json();
    setEntryScore(data.entry_score);
  };

  // Check-out
  const handleCheckout = async () => {
    if (!image) {
      alert("Please upload an image");
      return;
    }

    const formData = new FormData();
    formData.append("image", image);

    const res = await fetch("http://127.0.0.1:5000/checkout", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`
      },
      body: formData
    });

    const data = await res.json();
    setExitScore(data.exit_score);
    setAverageScore(data.average_score);
    setFinalWage(data.final_wage);
  };

  return (
    <div className="min-h-screen bg-[#0b0f14] text-gray-200 px-8 py-6">
      
      {/* Header */}
      <div className="flex justify-between items-center mb-10">
        <h1 className="text-3xl font-bold">
          Worker Safety Dashboard
        </h1>

        <button
          onClick={handleLogout}
          className="px-5 py-2 bg-[#111827] border border-gray-700 rounded-lg hover:border-red-500 transition"
        >
          Logout
        </button>
      </div>

      {/* Actions */}
      <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 mb-10">
        <h2 className="text-xl font-semibold mb-4">
          Actions
        </h2>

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
        </div>
      </div>

      {/* Scores */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-10">
        <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 text-center">
          <p className="text-gray-400 mb-2">Entry Score</p>
          <p className="text-3xl font-bold">
            {entryScore ?? "-"}
          </p>
        </div>

        <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 text-center">
          <p className="text-gray-400 mb-2">Exit Score</p>
          <p className="text-3xl font-bold">
            {exitScore ?? "-"}
          </p>
        </div>

        <div className="bg-[#111827] border border-gray-800 rounded-xl p-6 text-center">
          <p className="text-gray-400 mb-2">Average Score</p>
          <p className="text-3xl font-bold">
            {averageScore ?? "-"}
          </p>
        </div>
      </div>

      {/* Wage */}
      {finalWage !== null && (
        <div className="bg-[#052e16] border border-green-700 rounded-xl p-6 mb-10 text-center">
          <h2 className="text-xl font-semibold mb-2">
            Final Wage
          </h2>
          <p className="text-4xl font-bold text-green-400">
            ₹{finalWage}
          </p>
        </div>
      )}

      {/* Session Report */}
      <div className="bg-[#111827] border border-gray-800 rounded-xl p-6">
        <h2 className="text-xl font-semibold mb-4">
          Session Report
        </h2>

        <ul className="space-y-2 text-gray-300">
          <li>
            <b>Compliance Status:</b>{" "}
            {averageScore >= 70 ? (
              <span className="text-green-400">Safe</span>
            ) : (
              <span className="text-red-400">Unsafe</span>
            )}
          </li>
          <li>
            <b>System Mode:</b> Automated PPE Detection
          </li>
          <li>
            <b>Evaluation:</b> Real-time YOLO-based inference
          </li>
        </ul>
      </div>
    </div>
  );
}
