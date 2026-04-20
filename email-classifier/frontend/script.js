async function classifyEmail() {

    const subject = document.getElementById("subject").value;
    const body = document.getElementById("body").value;

    // Show loading
    document.getElementById("result").innerText = "Processing...";
    document.getElementById("priority").innerText = "";

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ subject, body })
        });

        const data = await response.json();

        document.getElementById("result").innerText = "Category: " + data.category;
        document.getElementById("priority").innerText = "Priority: " + data.priority;

    } catch (error) {
        document.getElementById("result").innerText = "Error connecting to backend";
    }
}