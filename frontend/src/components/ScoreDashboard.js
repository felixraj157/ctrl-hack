import React from "react";

export default function ScoreDashboard({ score }) {
  let color = "green";
  let status = "Authentic";

  if (score < 80) {
    color = "orange";
    status = "Suspicious";
  }

  if (score < 50) {
    color = "red";
    status = "High Risk";
  }

  return (
    <div style={{ border: `4px solid ${color}`, padding: 20, marginTop: 20 }}>
      <h2>Authenticity Score</h2>
      <h1>{score}%</h1>
      <p>Status: {status}</p>
    </div>
  );
}