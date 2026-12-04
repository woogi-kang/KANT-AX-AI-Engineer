const addButton = document.querySelector("#ad");
const countText = document.querySelector("#count");
let count = 0;

addButton.addEventListener("click", () => {
  count++;
  countText.textContent = `${count}잔`;
});
