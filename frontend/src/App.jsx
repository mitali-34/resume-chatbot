import { useState } from "react";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const askQuestion = async () => {
    if (!question.trim()) {
      return;
    }

    setLoading(true);
    setAnswer("");

    try {
      const response = await fetch("http://56.228.41.103:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: question,
        }),
      });

      const data = await response.json();

      setAnswer(data.answer);
    } catch (error) {
      console.error(error);
      setAnswer("Something went wrong. Please try again.");
    }

    setLoading(false);
  };

  return (
    <div className="app">

      <div className="chat-container">

        <h1>Resume Assistant</h1>

        <p className="subtitle">
          Ask anything about the resume
        </p>

        <div className="input-section">

          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder=" "
          />

          <button
            onClick={askQuestion}
            disabled={loading}
          >
            {loading ? "Thinking..." : "Ask"}
          </button>

        </div>

        {answer && (
          <div className="answer-box">

            <h2>Answer</h2>

            <p>{answer}</p>

          </div>
        )}

      </div>

    </div>
  );
}

export default App;