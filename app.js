const modal = document.querySelector("#creatorModal");
const createButton = document.querySelector("#createButton");
const generateButton = document.querySelector("#generateButton");
const toast = document.querySelector("#toast");
const videoCount = document.querySelector("#videoCount");

createButton.addEventListener("click", () => modal.showModal());

generateButton.addEventListener("click", (event) => {
  event.preventDefault();
  const topic = document.querySelector("#videoTopic").value.trim();
  if (!topic) {
    document.querySelector("#videoTopic").focus();
    return;
  }

  modal.close();
  showToast("Project added to the production queue");
  videoCount.textContent = String(Number(videoCount.textContent) + 1);
  document.querySelector("#videoTopic").value = "";
});

document.querySelector("#ideaButton").addEventListener("click", () => {
  modal.showModal();
  document.querySelector("#videoTopic").value = "Hidden island with a signal from 100 years ago";
  document.querySelector("#videoTopic").focus();
});

document.querySelectorAll(".nav-item[data-view]").forEach((item) => {
  item.addEventListener("click", () => {
    document.querySelectorAll(".nav-item").forEach((nav) => nav.classList.remove("active"));
    item.classList.add("active");
  });
});

document.querySelectorAll(".video-card").forEach((card) => {
  card.addEventListener("click", () => {
    document.querySelectorAll(".video-card").forEach((item) => item.classList.remove("selected"));
    card.classList.add("selected");

    if (card.dataset.video) {
      window.open(card.dataset.video, "_blank", "noopener");
    } else {
      showToast("Preview is being prepared");
    }
  });
});

function showToast(message) {
  toast.textContent = message;
  toast.classList.add("show");
  window.clearTimeout(showToast.timeout);
  showToast.timeout = window.setTimeout(() => toast.classList.remove("show"), 2600);
}
