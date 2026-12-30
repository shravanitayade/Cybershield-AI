import { useState } from "react";
import "./App.css";

// Our local Express backend.
const API_URL = "http://127.0.0.1:5000";

// Reusable component to display an analysis result.
function PredictionResult({ result }) {
  const isSpam = result.prediction === "spam";

  return (
    <section className="result-card">
      <h2>Analysis Result</h2>

      <p>
        Classification:{" "}
        <strong className={isSpam ? "spam" : "ham"}>
          {result.prediction.toUpperCase()}
        </strong>
      </p>

      <p>
        Spam model score:{" "}
        <strong>{result.spam_score.toFixed(4)}</strong>
      </p>

      <p>
        Classification threshold: {result.threshold}
      </p>

      <p className="note">
        This is an SMS spam classification estimate,
        not a verified fraud verdict.
      </p>
    </section>
  );
}

function App() {
  // Store the user's message.
  const [message, setMessage] = useState("");

  // Track whether a request is running.
  const [loading, setLoading] = useState(false);

  // Store the result returned by Express.
  const [result, setResult] = useState(null);

  // Store an error message, if any.
  const [error, setError] = useState("");

  // Run when the user submits the form.
  async function handleAnalyze(event) {
    event.preventDefault();

    const cleanedMessage = message.trim();

    // Validate the message before sending it.
    if (cleanedMessage.length === 0) {
      setError("Please enter a message.");
      setResult(null);
      return;
    }

    if (cleanedMessage.length > 5000) {
      setError("Message must be 5000 characters or fewer.");
      setResult(null);
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      // Send the message to our Express backend.
      const response = await fetch(
        `${API_URL}/api/analyze/message`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            message: cleanedMessage
          })
        }
      );

      // Read Express's JSON response.
      const data = await response.json();

      // Handle an unsuccessful HTTP response.
      if (!response.ok) {
        throw new Error(
          data.error || "Unable to analyze the message."
        );
      }

      // Check that the expected ML result exists.
      if (
        !data.result ||
        typeof data.result.prediction !== "string" ||
        typeof data.result.spam_score !== "number" ||
        typeof data.result.threshold !== "number"
      ) {
        throw new Error("Unexpected response from the backend.");
      }

      // Store the result so React can display it.
      setResult(data.result);

    } catch (err) {
      // Handle connection failures and other errors.
      setError(
        err.message || "Something went wrong."
      );

    } finally {
      // Stop displaying the loading state.
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header className="header">
        <div className="brand">
          <span className="shield-icon" aria-hidden="true">
            ◆
          </span>
          <h1>CyberShield AI</h1>
        </div>

        <p>AI-assisted message analysis</p>
      </header>

      <main className="container">
        <section className="analyzer-card">
          <h2>Analyze a Message</h2>

          <p className="description">
            Enter a message to check whether our
            experimental model classifies it as spam or ham.
          </p>

          <form onSubmit={handleAnalyze}>
            <label htmlFor="message">
              Message text
            </label>

            <textarea
              id="message"
              rows="6"
              maxLength={5000}
              placeholder="Type a message here..."
              value={message}
              onChange={(event) => {
                setMessage(event.target.value);
                setResult(null);
                setError("");
              }}
            />

            <p className="character-count">
              {message.length} / 5000 characters
            </p>

            <button
              type="submit"
              disabled={loading}
            >
              {loading ? "Analyzing..." : "Analyze Message"}
            </button>
          </form>

          {error && (
            <p className="error" role="alert">
              {error}
            </p>
          )}

          {result && (
            <PredictionResult result={result} />
          )}
        </section>

        <p className="privacy-note">
          Use fictional test messages. Do not enter passwords,
          OTPs, or private account information.
        </p>
      </main>
    </div>
  );
}

export default App;