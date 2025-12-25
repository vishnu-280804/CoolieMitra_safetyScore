import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Signup() {
  const [name, setName] = useState("");
  const [workerId, setWorkerId] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  const handleSignup = async () => {
    if (!name || !workerId || !password) {
      alert("All fields are required");
      return;
    }

    const res = await fetch("http://127.0.0.1:5000/api/auth/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name,
        worker_id: workerId,
        password
      })
    });

    const data = await res.json();

    if (res.ok) {
      navigate("/login");
    } else {
      alert(data.error);
    }
  };

  return (
    <div className="min-h-screen bg-[#0b0f14] flex items-center justify-center px-4">
      
      {/* Card */}
      <div className="w-full max-w-md bg-[#111827] border border-gray-800 rounded-2xl p-8 shadow-xl">
        
        {/* Header */}
        <h2 className="text-3xl font-bold text-white mb-2 text-center">
          Create Worker Account
        </h2>
        <p className="text-gray-400 text-center mb-8">
          Register to access the safety monitoring system
        </p>

        {/* Inputs */}
        <div className="space-y-4">
          <input
            type="text"
            placeholder="Full Name"
            value={name}
            onChange={(e) => setName(e.target.value)}
            className="w-full px-4 py-3 rounded-lg bg-[#0b0f14] border border-gray-700 text-gray-200 placeholder-gray-500 focus:outline-none focus:border-blue-500"
          />

          <input
            type="text"
            placeholder="Worker ID"
            value={workerId}
            onChange={(e) => setWorkerId(e.target.value)}
            className="w-full px-4 py-3 rounded-lg bg-[#0b0f14] border border-gray-700 text-gray-200 placeholder-gray-500 focus:outline-none focus:border-blue-500"
          />

          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className="w-full px-4 py-3 rounded-lg bg-[#0b0f14] border border-gray-700 text-gray-200 placeholder-gray-500 focus:outline-none focus:border-blue-500"
          />
        </div>

        {/* Button */}
        <button
          onClick={handleSignup}
          className="w-full mt-6 py-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-semibold transition"
        >
          Sign Up
        </button>

        {/* Footer */}
        <p className="text-gray-400 text-sm text-center mt-6">
          Already have an account?{" "}
          <span
            onClick={() => navigate("/login")}
            className="text-blue-500 cursor-pointer hover:underline"
          >
            Sign In
          </span>
        </p>
      </div>
    </div>
  );
}
