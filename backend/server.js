const express = require("express")
const cors = require("cors")
const axios = require("axios")

const app = express()

app.use(cors())
app.use(express.json({limit:"10mb"}))

app.post("/analyze", async (req,res)=>{

    try{

        const response = await axios.post(
            "http://127.0.0.1:8000/predict",
            req.body
        )

        // Convert authenticity_score (0-1) to score (0-100)
        const scoreValue = Math.round(response.data.authenticity_score * 100);

        res.json({
            score: scoreValue,
            status: response.data.status
        })

    }catch(error){

        res.json({
            score:50,
            message:"AI model not responding"
        })

    }

})

app.listen(5000,()=>{
    console.log("Backend running on http://localhost:5000")
})