import Hero from "../components/Hero";
import Problem from "../components/Problem";
import Tech from "../components/Tech";
import Workflow from "../components/WorkFlow";
import React from "react";
import CTA from "../components/CTA";

export default function Landing() {
  return (
    <div className="bg-[#0b0f14] text-gray-200 min-h-screen">
      <Hero />
      <Problem />
      <Workflow />
      <Tech />
      <CTA />
    </div>
  );
}