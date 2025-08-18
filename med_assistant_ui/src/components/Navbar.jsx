import React from "react";

export default function Navbar() {
  return (
    <nav className="w-full bg-white shadow-md py-4 px-8 flex justify-between items-center fixed top-0 left-0 z-50">
      <div className="text-2xl font-bold text-teal-500 font-montserrat">
        MediCare AI
      </div>
      <div className="space-x-6 text-gray-700 font-medium">
        <a href="#home" className="hover:text-sky-500 transition">Home</a>
        <a href="#features" className="hover:text-sky-500 transition">Features</a>
        <a href="#about" className="hover:text-sky-500 transition">About</a>
        <a href="#contact" className="hover:text-sky-500 transition">Contact</a>
      </div>
      <button className=" text-white px-4 py-2 rounded-lg hover:bg-coral-600 transition" style={{ backgroundColor: "#FF6B6B" }}>
        Get Started
      </button>
    </nav>
  );
}
