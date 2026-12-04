const addButton = document.querySelector("#add");
const countText = document.querySelector("#count");
let count = 0;

function addOne() {
  count++;
  countText.textContent = `${count}잔`;
}

addButton.addEventListener("click", addOne());
