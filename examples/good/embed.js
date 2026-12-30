const HOST = "https://partner.example";
function resize() {
  const h = document.getElementById("app").offsetHeight;
  parent.postMessage({ height: h }, HOST);
}
window.addEventListener("message", (e) => {
  if (e.origin !== HOST) return;
});
