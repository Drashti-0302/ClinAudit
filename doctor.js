
/* ===========================================================
   ClinAudit Doctor Portal
   Clean Version
=========================================================== */

const API_BASE = "http://127.0.0.1:5000";



/* =========================
   GLOBAL VARIABLES
========================= */

let selectedFile = null;
let latestPrediction = null;

/* =========================
   INITIALIZE
========================= */

window.onload = () => {

    setCurrentDate();

    attachEvents();

    loadRecentRecords();

};

/* =========================
   EVENTS
========================= */

function attachEvents() {

    uploadBtn.addEventListener("click", () => {

        fileInput.click();

    });

    fileInput.addEventListener("change", handleFile);

    predictBtn.addEventListener("click", predictDisease);

    clearBtn.addEventListener("click", clearForm);

    blockchainBtn.addEventListener("click", logToBlockchain);

}

/* =========================
   DATE
========================= */

function setCurrentDate() {

    const today = new Date();

    currentDate.textContent = today.toLocaleDateString();

}

/* =========================
   TOAST
========================= */

function showToast(message) {

    if (!toast) return;

    toastMessage.innerText = message;

    toast.classList.add("show");

    setTimeout(() => {

        toast.classList.remove("show");

    }, 2500);

}

/* =========================
   IMAGE UPLOAD
========================= */

function handleFile(event) {

    const file = event.target.files[0];

    if (!file) return;

    selectedFile = file;

    fileName.textContent = file.name;

    const reader = new FileReader();

    reader.onload = function (e) {

        previewImage.src = e.target.result;

        previewImage.style.display = "block";

    };

    reader.readAsDataURL(file);

}

/* =========================
   CLEAR
========================= */

function clearForm() {

    selectedFile = null;

    fileInput.value = "";

    fileName.textContent = "No file selected";

    previewImage.src = "";

    previewImage.style.display = "none";

    predictionResult.textContent = "Awaiting Prediction";

    confidenceResult.textContent = "0%";

    confidenceBar.style.width = "0%";

    doctorDiagnosis.value = "";

    transactionHash.textContent = "Transaction Not Available";

}

/* =========================
   RESET RESULT
========================= */

function resetPrediction() {

    predictionResult.textContent = "Awaiting Prediction";

    confidenceResult.textContent = "0%";

    confidenceBar.style.width = "0%";

}

/* =========================
   IMAGE UPLOAD
========================= */

function handleFile(event) {

    const file = event.target.files[0];

    if (!file) return;

    selectedFile = file;

    fileName.textContent = file.name;

    const reader = new FileReader();

    reader.onload = function (e) {

        previewImage.src = e.target.result;

        previewImage.style.display = "block";

    };

    reader.readAsDataURL(file);

}

/* =========================
   CLEAR
========================= */

function clearForm() {

    selectedFile = null;

    fileInput.value = "";

    fileName.textContent = "No file selected";

    previewImage.src = "";

    previewImage.style.display = "none";

    predictionResult.textContent = "Awaiting Prediction";

    confidenceResult.textContent = "0%";

    confidenceBar.style.width = "0%";

    doctorDiagnosis.value = "";

    transactionHash.textContent = "Transaction Not Available";

}

/* =========================
   RESET RESULT
========================= */

function resetPrediction() {

    predictionResult.textContent = "Awaiting Prediction";

    confidenceResult.textContent = "0%";

    confidenceBar.style.width = "0%";

}

/* =========================
   AI PREDICTION
========================= */
async function predictDisease() {

    alert("1. Function Started");

    if (!selectedFile) {
        alert("2. No file selected");
        return;
    }

    alert("3. File Selected");

    const formData = new FormData();
    formData.append("file", selectedFile);

    alert("4. Before Fetch");

    try {

        alert("A");

        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            body: formData
        });

        alert("B");

        const data = await response.json();

        alert("C");

        predictionResult.innerText = data.prediction;

        alert("D");

        confidenceResult.innerText = data.confidence + "%";

        alert("E");

        confidenceBar.style.width = data.confidence + "%";

        alert("F");

    } catch (e) {

        alert("ERROR: " + e);

        console.error(e);

    }

}


async function loadRecentRecords() {

}

async function logToBlockchain() {

}
