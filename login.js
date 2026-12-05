// ======================================================
// ClinAudit Login
// ======================================================

let connectedWallet = null;

const walletBtn = document.getElementById("walletBtn");
const continueBtn = document.getElementById("continueBtn");
const walletStatus = document.getElementById("walletAddress");
const portal = document.getElementById("portal");

// ------------------------------------------------------
// Connect MetaMask
// ------------------------------------------------------

walletBtn.addEventListener("click", async () => {

    if (typeof window.ethereum === "undefined") {

        alert("MetaMask is not installed.");
        return;

    }

    try {

        const accounts = await window.ethereum.request({
            method: "eth_requestAccounts"
        });

        connectedWallet = accounts[0];

        walletStatus.innerHTML =
            "<strong>Connected:</strong><br>" + connectedWallet;

        walletBtn.innerHTML = "✅ Wallet Connected";

        walletBtn.style.background = "#16a34a";

    }

    catch (err) {

        alert("Wallet connection cancelled.");

    }

});

// ------------------------------------------------------
// Continue
// ------------------------------------------------------

continueBtn.addEventListener("click", () => {

    if (!connectedWallet) {

        alert("Please connect MetaMask first.");
        return;

    }

    if (portal.value === "") {

        alert("Please select a portal.");
        return;

    }

    localStorage.setItem("walletAddress", connectedWallet);
    localStorage.setItem("selectedPortal", portal.value);

    if (portal.value === "doctor") {

        window.location.href = "doctor.html";

    }

    else if (portal.value === "patient") {

        window.location.href = "patient.html";

    }

    else {

        window.location.href = "admin.html";

    }

});