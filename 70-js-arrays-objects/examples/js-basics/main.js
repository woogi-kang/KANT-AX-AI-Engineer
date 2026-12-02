const button = document.querySelector("#add");
const countText = document.querySelector("#count");
const orders = [];

button.addEventListener("click", () => {
  orders.push("라떼");
  countText.textContent = `${orders.length}잔`;
  console.log(orders);
});
