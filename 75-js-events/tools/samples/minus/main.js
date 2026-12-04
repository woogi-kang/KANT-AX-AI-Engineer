const addButton = document.querySelector("#add");
const subButton = document.querySelector("#sub");
const countText = document.querySelector("#count");
let count = 0;

addButton.addEventListener("click", () => {
  count++;
  countText.textContent = `${count}잔`;
});

subButton.addEventListener("click", () => {
  if (count > 0) {
    count--;
  }
  countText.textContent = `${count}잔`;
});
