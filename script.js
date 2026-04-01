function updateData(){

    let steps = Math.floor(Math.random()*10000);
    let sleep = Math.floor(Math.random()*8);
    let spo2 = 90 + Math.floor(Math.random()*10);
    let water = Math.floor(Math.random()*10);

    document.getElementById("steps").innerText = steps;
    document.getElementById("sleep").innerText = sleep + " hrs";
    document.getElementById("spo2").innerText = spo2 + "%";
    document.getElementById("water").innerText = water + " glasses";

    fetch("http://127.0.0.1:5000/analyze",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body: JSON.stringify({
            inactive_hours: 8 - sleep,
            meal_taken: Math.random() > 0.5
        })
    })
    .then(res=>res.json())
    .then(data=>{
        document.getElementById("status").innerText = data.status;
        document.getElementById("score").innerText = "Risk Score: " + data.risk_score;

        if(data.status === "High Risk"){
            let alerts = JSON.parse(localStorage.getItem("alerts")) || [];
            alerts.push("⚠ High Risk Detected!");
            localStorage.setItem("alerts", JSON.stringify(alerts));
        }
    });
}