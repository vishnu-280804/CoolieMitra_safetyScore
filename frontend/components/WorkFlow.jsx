import React from "react";
export default function Workflow() {
  const steps = [
    { icon: "📷", title: "Entry Image Capture" },
    { icon: "🧠", title: "YOLOv8 PPE Detection" },
    { icon: "📊", title: "Safety Score Calculation" },
    { icon: "💰", title: "Wage Evaluation" }
  ];

  return (
    <section className="py-24 bg-[#0b0f14] text-center">
      <h2 className="text-3xl font-bold mb-12">
        System Workflow
      </h2>

      <div className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-6 px-6">
        {steps.map((step, idx) => (
          <div
            key={idx}
            className="bg-[#111827] border border-gray-800 rounded-xl p-6 hover:border-blue-500 transition"
          >
            <div className="text-3xl mb-4">{step.icon}</div>
            <p className="text-gray-300 font-medium">
              {step.title}
            </p>
          </div>
        ))}
      </div>
    </section>
  );
}
