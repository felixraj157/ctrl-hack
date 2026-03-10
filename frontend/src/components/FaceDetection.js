import React, { useEffect, useRef } from "react";
import * as faceLandmarksDetection from "@tensorflow-models/face-landmarks-detection";
import * as tf from "@tensorflow/tfjs";

function FaceDetection() {

  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  useEffect(() => {

    async function setupCamera() {

      const video = videoRef.current;

      const stream = await navigator.mediaDevices.getUserMedia({
        video: true
      });

      video.srcObject = stream;

      await video.play();

      return video;

    }

    async function runDetection() {

      await tf.ready();

      const model = faceLandmarksDetection.SupportedModels.MediaPipeFaceMesh;

      const detector = await faceLandmarksDetection.createDetector(model, {
        runtime: "tfjs"
      });

      const video = await setupCamera();

      detect(detector, video);

    }

    async function detect(detector, video) {

      const faces = await detector.estimateFaces(video);

      const canvas = canvasRef.current;
      const ctx = canvas.getContext("2d");

      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

      if (faces.length > 0) {

        const keypoints = faces[0].keypoints;

        const leftEyeTop = keypoints[159];
        const leftEyeBottom = keypoints[145];

        const blinkDistance =
          Math.abs(leftEyeTop.y - leftEyeBottom.y);

        if (blinkDistance < 5) {

          console.log("Blink detected");

        }

        ctx.strokeStyle = "lime";
        ctx.lineWidth = 3;

        const nose = keypoints[1];

        ctx.strokeRect(
          nose.x - 100,
          nose.y - 100,
          200,
          200
        );

      }

      requestAnimationFrame(() => detect(detector, video));

    }

    runDetection();

  }, []);

  return (

    <div>

      <video
        ref={videoRef}
        style={{ display: "none" }}
      />

      <canvas
        ref={canvasRef}
        width="640"
        height="480"
      />

    </div>

  );

}

export default FaceDetection;