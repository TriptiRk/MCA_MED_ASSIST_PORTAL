import React from "react";

export default function Home() {
  return (
    <section
      id="home"
      className="h-screen flex flex-col justify-center items-center text-center px-6"
      style={{ backgroundColor: "#F8F9FA" }}
    >
      <h1 className="text-5xl font-bold mb-4 text-teal-500 font-montserrat">
        Your Trusted AI Medical Assistant
      </h1>
      <p className="text-lg max-w-2xl text-gray-700 mb-8">
        Get instant symptom checks, doctor recommendations, and health guidance.
        We combine AI technology with care, so you always feel supported.
      </p>
      <button
        className="text-white text-lg px-6 py-3 rounded-lg shadow-lg transition"
        style={{ backgroundColor: "#3498DB" }}
      >
        Try Now
      </button>
    </section>
  );
}
