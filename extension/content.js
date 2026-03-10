const video = document.querySelector("video")

const canvas = document.createElement("canvas")
const ctx = canvas.getContext("2d")

async function analyzeFrame(){

if(!video) return

canvas.width = video.videoWidth
canvas.height = video.videoHeight

ctx.drawImage(video,0,0)

const frame = canvas.toDataURL("image/jpeg")

const res = await fetch("http://localhost:5000/analyze",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({frame})
})

const data = await res.json()

showScore(data.score)

}

setInterval(analyzeFrame,2000)

function showScore(score){

let badge = document.getElementById("deepfake-score")

if(!badge){
badge = document.createElement("div")
badge.id="deepfake-score"
document.body.appendChild(badge)
}

badge.innerText = "Authenticity: "+score+"%"

}