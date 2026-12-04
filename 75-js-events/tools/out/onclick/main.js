const countText = document.querySelector("#count");
let count = 0;

function addOne() {
  count++;
  countText.textContent = `${count}잔`;
}
