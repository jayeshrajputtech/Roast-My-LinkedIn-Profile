import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [url, setUrl] = useState("");
  const [roast, setRoast] = useState("");
  const [loading, setLoading] = useState(false);
  const [loadingText, setLoadingText] = useState("Roasting");
  const [error, setError] = useState("");

  // Lambda Function URL
  const functionUrl = process.env.VITE_LAMBDA_FUNCTION_URL;
  ; // Replace with your actual Lambda Function URL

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
    setRoast(""); // Clear previous roast
    setError(""); // Clear previous errors

    // Validate LinkedIn URL
    const linkedInRegex = /^(https?:\/\/)?(www\.)?linkedin\.com\/in\/.*$/;
    if (!linkedInRegex.test(url)) {
      setError("Please enter a valid LinkedIn profile URL.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(functionUrl, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ linkedin_url: url }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! Status: ${response.status}`);
      }

      const data = await response.json();
      setRoast(data.roast);
    } catch (error) {
      setError("Error generating roast. Please try again!");
      console.error("Error:", error);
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
        {error && <p style={{ color: "red" }}>{error}</p>}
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
