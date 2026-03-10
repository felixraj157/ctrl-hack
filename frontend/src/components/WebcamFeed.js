import React from "react"
import Webcam from "react-webcam"

export default function WebcamFeed({webcamRef}){

return(

<Webcam
ref={webcamRef}
screenshotFormat="image/jpeg"
width={640}
height={480}

/>

)

}