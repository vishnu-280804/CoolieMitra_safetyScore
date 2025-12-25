import React from "react";
import { useNavigate } from "react-router-dom";

export default function Hero() {
  const navigate = useNavigate();

  return (
    <section className="min-h-screen flex flex-col justify-center items-center text-center px-6">
      
      {/* Top right auth buttons */}
      <div className="absolute top-6 right-6 flex gap-4">
        <button
          onClick={() => navigate("/login")}
          className="px-5 py-2 border border-gray-500 rounded text-gray-200 hover:bg-gray-800"
        >
          Sign In
        </button>
        <button
          onClick={() => navigate("/signup")}
          className="px-5 py-2 bg-blue-600 rounded text-white hover:bg-blue-700"
        >
          Sign Up
        </button>
      </div>

      <h1 className="text-5xl font-bold mb-6 leading-tight">
        AI-Driven Construction Safety
      </h1>

      <p className="text-gray-400 max-w-2xl mb-10 text-lg">
        Automated PPE detection using YOLOv8 with real-time safety scoring
        and fair wage calculation — no manual supervision.
      </p>

      <button
        onClick={() => navigate("/login")}
        className="px-8 py-3 bg-blue-600 rounded text-white text-lg hover:bg-blue-700"
      >
        Explore System
      </button>
    </section>
  );
}
