const questionsText = [
    "My wrists and ankles are naturally thin",
    "I have narrow shoulders and hips",
    "I gain muscle slowly",
    "I gain muscle easily with training",
    "My muscles look full even without training",
    "I lose muscle quickly if I stop exercising",
    "I gain fat easily when overeating",
    "Fat accumulates mostly around my belly",
    "I lose fat slowly",
    "I feel hungry frequently",
    "I gain weight easily on carbs",
    "I stay lean even when inactive",
    "My body looks lean and linear",
    "My body looks athletic and muscular",
    "My body looks soft or rounded"
];

const questionsDiv = document.getElementById("questions");

// Build form dynamically
questionsText.forEach((text, index) => {
    const qNum = index + 1;
    const block = document.createElement("div");
    block.className = "question-block";

    block.innerHTML = `
        <label>Q${qNum}. ${text}</label>
        <select name="q${qNum}" required>
            <option value="">Select</option>
            <option value="1">1 - Strongly Disagree</option>
            <option value="2">2</option>
            <option value="3">3</option>
            <option value="4">4</option>
            <option value="5">5 - Strongly Agree</option>
        </select>
    `;
    questionsDiv.appendChild(block);
});

document.getElementById("phenotypeForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData(e.target);
    const payload = {};

    for (let [key, value] of formData.entries()) {
        payload[key] = Number(value);
    }

    const resultDiv = document.getElementById("result");
    resultDiv.classList.add("hidden");

    try {
        const response = await fetch("http://127.0.0.1:8000/score", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        resultDiv.innerHTML = `
            <h3>Result</h3>
            <p><strong>Phenotype:</strong> ${data.phenotype}</p>
            <p><strong>Confidence:</strong> ${data.confidence}</p>
            <pre>${JSON.stringify(data.all_scores, null, 2)}</pre>
        `;

        resultDiv.classList.remove("hidden");

    } catch (error) {
        resultDiv.innerHTML = "<p>Error connecting to scoring API</p>";
        resultDiv.classList.remove("hidden");
    }
});
