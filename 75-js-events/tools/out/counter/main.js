const addButton = document.querySelector("#add");
const countText = document.querySelector("#count");
let count = 0;

addButton.addEventListener("click", () => {
  count++;
  countText.textContent = `${count}잔`;
});
