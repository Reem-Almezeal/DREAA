let seconds = 0;
let isMuted = false;
let localStream = null;

const timer = document.getElementById("activeCallTimer");
const muteBtn = document.getElementById("muteBtn");
const micStatus = document.getElementById("micStatus");

const openEndModalBtn = document.getElementById("openEndModalBtn");
const closeEndModalBtn = document.getElementById("closeEndModalBtn");
const endCallModal = document.getElementById("endCallModal");
const durationSecondsInput = document.getElementById("durationSecondsInput");

setInterval(() => {
    seconds++;

    const min = String(Math.floor(seconds / 60)).padStart(2, "0");
    const sec = String(seconds % 60).padStart(2, "0");

    timer.textContent = `${min}:${sec}`;
}, 1000);

async function startAudio() {
    try {
        localStream = await navigator.mediaDevices.getUserMedia({
            audio: true,
            video: false
        });

        micStatus.textContent = "تم تشغيل الميكروفون بنجاح.";
    } catch (error) {
        micStatus.textContent = "لم يتم السماح باستخدام الميكروفون.";
        console.error(error);
    }
}

muteBtn.addEventListener("click", () => {
    if (!localStream) return;

    isMuted = !isMuted;

    localStream.getAudioTracks().forEach(track => {
        track.enabled = !isMuted;
    });

    muteBtn.classList.toggle("active-muted");

    muteBtn.querySelector("span").textContent = isMuted
        ? "إلغاء الكتم"
        : "كتم الصوت";
});

openEndModalBtn.addEventListener("click", () => {
    durationSecondsInput.value = seconds;
    endCallModal.classList.add("show");
});

closeEndModalBtn.addEventListener("click", () => {
    endCallModal.classList.remove("show");
});

startAudio();