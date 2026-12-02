let count = 0;
const button = document.querySelector("button");
button.addEventListener("click", () => {
  count = count + 1;
  document.querySelector("#count").textContent = count;
});
