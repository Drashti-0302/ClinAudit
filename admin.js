document.addEventListener("DOMContentLoaded", () => {

    // ==========================
    // Current Date
    // ==========================

    const currentDate = document.getElementById("currentDate");

    if (currentDate) {

        currentDate.textContent = new Date().toLocaleDateString("en-IN", {
            day: "2-digit",
            month: "long",
            year: "numeric"
        });

    }

    // ==========================
    // Dashboard Statistics
    // ==========================

    const dashboard = {

        patients: 1248,

        doctors: 84,

        predictions: 5892,

        blockchain: 5615,

        accuracy: 94.82

    };

    console.table(dashboard);

    // ==========================
    // Quick Action Buttons
    // ==========================

    const buttons = document.querySelectorAll(".action-grid button");

    buttons.forEach(button => {

        button.addEventListener("click", function () {

            const action = this.innerText;

            switch (action) {

                case "Export Audit Report":

                    alert("Audit Report exported successfully.");

                    break;

                case "Sync Blockchain":

                    alert("Blockchain synchronized successfully.");

                    break;

                case "Retrain AI Model":

                    alert("AI Model retraining started.");

                    break;

                case "Backup Database":

                    alert("Database backup completed.");

                    break;

                default:

                    alert(action);

            }

        });

    });

    // ==========================
    // Fake Live Status
    // ==========================

    const badges = document.querySelectorAll(".panel-badge");

    badges.forEach(badge => {

        badge.style.background = "#e8fff0";

        badge.style.color = "#14804a";

    });

    // ==========================
    // Console Welcome
    // ==========================

    console.log("%cClinAudit Admin Portal Loaded",
        "color:#0d4f8b;font-size:16px;font-weight:bold");

    console.log("Backend Status : Online");

    console.log("Blockchain : Connected");

    console.log("AI Model : Loaded");

    console.log("Database : Connected");

});