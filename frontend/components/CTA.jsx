import React from "react";
import { useNavigate } from "react-router-dom";

export default function CTA() {
  const navigate = useNavigate();

  return (
    <section className="py-24 text-center">
      <h2 className="text-3xl font-bold mb-6">
        Ready to Get Started?
      </h2>
      <p className="text-gray-400 mb-8">
        Smart safety monitoring. Fair wage calculation. Zero compromise.
      </p>

      <button
        onClick={() => navigate("/signup")}
        className="px-8 py-3 bg-blue-600 rounded text-white hover:bg-blue-700"
      >
        Get Started
      </button>
    </section>
  );
}

