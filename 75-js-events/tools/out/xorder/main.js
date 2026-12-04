const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];
const form = document.querySelector("#order");
const menuSelect = document.querySelector("#menu");
const qtyInput = document.querySelector("#qty");
const result = document.querySelector("#result");
const ordersList = document.querySelector("#orders");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const menu = menus.find((m) => m.name === menuSelect.value);
  const qty = Number(qtyInput.value);
  const li = document.createElement("li");
  li.textContent = `${menu.name} ${qty}잔 ${menu.price * qty}원`;
  ordersList.append(li);
  result.textContent = `${menu.name} ${qty}잔 주문 받았어요`;
});
