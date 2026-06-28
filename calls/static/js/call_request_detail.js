const callId = document.getElementById("call-id").value;
const activeUrl = document.getElementById("active-url").value;

const statusText = document.getElementById("statusText");

function checkCallStatus() {
    fetch(`/calls/api/calls/${callId}/status/`)
        .then(response => response.json())
        .then(data => {

            if (!data.success) return;

            statusText.textContent = data.status_display;

            if (data.status === "accepted") {
                window.location.href = activeUrl;
            }

            if (data.status === "rejected") {
                statusText.textContent = "تم رفض الطلب من العميل";
            }
        })
        .catch(error => console.error(error));
}

setInterval(checkCallStatus, 2000);

let seconds = 120;

const timer = document.getElementById("waitingTimer");

setInterval(() => {

    if (seconds <= 0) {
        return;
    }

    seconds--;

    const min = String(Math.floor(seconds / 60)).padStart(2, "0");
    const sec = String(seconds % 60).padStart(2, "0");

    timer.textContent = `${min}:${sec}`;

}, 1000);