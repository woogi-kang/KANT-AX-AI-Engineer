const countText = document.querySelector("#count");
const moreInput = document.querySelector("#more");
const addButton = document.querySelector("#add");
let count = 1;

addButton.addEventListener("click", () => {
  count = count + Number(moreInput.value);
  countText.textContent = `${count}잔`;
  console.log(typeof moreInput.value, count);
});
