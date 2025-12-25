import React from "react";
export default function Tech() {
  const techStack = [
    "YOLOv8",
    "Flask",
    "React",
    "MongoDB",
    "OpenCV",
    "Vite"
  ];

  return (
    <section className="py-24 bg-gradient-to-b from-[#0b0f14] to-black text-center">
      <h2 className="text-3xl font-bold mb-12">
        Technology Stack
      </h2>

      <div className="flex flex-wrap justify-center gap-4">
        {techStack.map((tech) => (
          <span
            key={tech}
            className="px-6 py-3 bg-[#111827] border border-gray-700 rounded-full text-gray-200 hover:border-blue-500 transition"
          >
            {tech}
          </span>
        ))}
      </div>
    </section>
  );
}

