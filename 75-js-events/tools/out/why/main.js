const button = document.querySelector("#add");
const countText = document.querySelector("#count");
let count = 0;

count++;
countText.textContent = `${count}잔`;
console.log("count:", count);
