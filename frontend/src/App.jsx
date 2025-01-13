import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [url, setUrl] = useState("");
  const [roast, setRoast] = useState("");
  const [loading, setLoading] = useState(false);
  const [loadingText, setLoadingText] = useState("Roasting");

  useEffect(() => {
    let interval;
    if (loading) {
      interval = setInterval(() => {
        setLoadingText((prev) =>
          prev.endsWith("....") ? "Roasting" : prev + "."
        );
      }, 500);
    } else {
      setLoadingText("Roasting");
    }
    return () => clearInterval(interval);
  }, [loading]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setRoast(""); // Clear previous roast

    try {
      const response = await fetch("http://localhost:5000/roast", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ linkedin_url: url }),
      });

      const data = await response.json();
      setRoast(data.roast);
    } catch (error) {
      setRoast("Error generating roast. Please try again!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <h1>Roast My LinkedIn Profile</h1>
      <div className="content-box">
        <form onSubmit={handleSubmit} className="form-container">
          <input
            type="url"
            placeholder="Enter LinkedIn URL"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            required
          />
          <button type="submit" disabled={loading}>
            {loading ? "Roasting..." : "Roast Me"}
          </button>
        </form>

        {loading && <p className="loading-text">{loadingText}</p>}
        {roast && (
          <div className="roast-box">
            <p>{roast}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
