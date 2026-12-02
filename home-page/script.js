const startBtn = document.getElementById("startBtn");
const quickStart = document.getElementById("quickstart");

if (startBtn && quickStart) {
  startBtn.addEventListener("click", () => {
    quickStart.classList.toggle("hidden");
  });
}

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("./sw.js").catch(() => {});
  });
}
