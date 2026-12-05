// ===============================
// ClinAudit Patient Portal
// ===============================

document.addEventListener("DOMContentLoaded", () => {

    initializeDashboard();

    attachButtonEvents();

});

function initializeDashboard() {

    const today = new Date();

    console.log("Patient Dashboard Loaded");

    console.log(today);

}

function attachButtonEvents() {

    const buttons = document.querySelectorAll("button");

    buttons.forEach(button => {

        button.addEventListener("click", function () {

            const text = this.innerText;

            switch (text) {

                case "Download PDF":

                    showNotification(
                        "Medical Report Download Started"
                    );

                    break;

                case "Verify Record":

                    showNotification(
                        "Blockchain Verification Successful"
                    );

                    break;

                case "View Images":

                    showNotification(
                        "Opening Previous X-Ray Images..."
                    );

                    break;

                case "View Details":

                    showNotification(
                        "Appointment Details Loaded"
                    );

                    break;

            }

        });

    });

}

function showNotification(message) {

    const notification = document.createElement("div");

    notification.className = "toast";

    notification.innerHTML = message;

    document.body.appendChild(notification);

    setTimeout(() => {

        notification.classList.add("show");

    }, 100);

    setTimeout(() => {

        notification.classList.remove("show");

    }, 3000);

    setTimeout(() => {

        notification.remove();

    }, 3500);

}