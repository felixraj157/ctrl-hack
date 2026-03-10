import React, { useRef, useEffect, useState } from "react";
import Webcam from "react-webcam";

function App() {

  const webcamRef = useRef(null);
  const canvasRef = useRef(null);

  const [score, setScore] = useState("-");
  const [status, setStatus] = useState("Waiting...");

  const captureFrame = async () => {

    const imageSrc = webcamRef.current.getScreenshot();

    const response = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        image: imageSrc
      })
    });

    const data = await response.json();

    setScore(data.authenticity_score);
    setStatus(data.status);

    drawBox(data.face, data.status, data.authenticity_score);
  };


  const drawBox = (face, status, score) => {

    const canvas = canvasRef.current;
    const ctx = canvas.getContext("2d");

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    if (!face) return;

    ctx.strokeStyle = status === "Verified" ? "lime" : "red";
    ctx.lineWidth = 3;

    ctx.strokeRect(face.x, face.y, face.w, face.h);

    ctx.fillStyle = "black";
    ctx.fillRect(face.x, face.y - 30, 200, 30);

    ctx.fillStyle = "white";
    ctx.font = "16px Arial";
    ctx.fillText(`${status} (${score})`, face.x + 5, face.y - 10);
  };


  useEffect(() => {

    const interval = setInterval(() => {
      captureFrame();
    }, 1000);

    return () => clearInterval(interval);

  }, []);


  return (
    <div style={{ textAlign: "center" }}>

      <h1>AI Deepfake Identity Shield</h1>

      <div style={{ position: "relative", width: "640px", margin: "auto" }}>

        <Webcam
          ref={webcamRef}
          screenshotFormat="image/jpeg"
          width={640}
          height={480}
          style={{
            transform: "scaleX(-1)"
          }}
        />

        <canvas
          ref={canvasRef}
          width={640}
          height={480}
          style={{
            position: "absolute",
            top: 0,
            left: 0
          }}
        />

      </div>

      <h2>Authenticity Score: {score}</h2>
      <h2>Status: {status}</h2>

    </div>
  );
}

export default App;