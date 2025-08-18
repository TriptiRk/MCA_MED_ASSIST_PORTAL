/*import { BrowserRouter } from "react-router-dom";
import Navbar from "./components/Navbar";


/*export default function App() {
  return (
    <BrowserRouter>

      <Navbar />
       <h1 className="text-4xl font-bold text-pink-500">
      Hello Tailwind 🎉
     </h1>
      <h1 className="text-center text-4xl mt-10"> Welcome to AI_Medical_Assistant!</h1>
    </BrowserRouter>
  );
}*/
import React from "react";
import Navbar from "./components/Navbar";
import Home from "./components/Home";

function App() {
  return (
    <div>
      <Navbar />
      <Home />
    </div>
  );
}

export default App;

