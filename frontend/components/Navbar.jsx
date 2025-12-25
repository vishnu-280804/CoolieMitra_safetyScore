import { Link } from "react-router-dom";
import React from "react";
export default function Navbar() {
  return (
    <nav className="fixed top-0 w-full z-50 bg-dark text-white px-10 py-4 flex justify-between">
      <Link to="/" className="text-primary font-bold text-xl">
        PPE Safety AI
      </Link>

      <div className="space-x-6">
        <Link to="/login">Login</Link>
        <Link
          to="/signup"
          className="bg-primary text-black px-4 py-2 rounded-lg"
        >
          Sign Up
        </Link>
      </div>
    </nav>
  );
}
