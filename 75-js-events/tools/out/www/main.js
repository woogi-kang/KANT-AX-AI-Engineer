const form = document.querySelector("#order");
const menuSelect = document.querySelector("#menu");
const qtyInput = document.querySelector("#qty");
const result = document.querySelector("#result");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  result.textContent = `${menuSelect.value} ${qtyInput.value}잔 주문 받았어요`;
  console.log(menuSelect.value, qtyInput.value);
});
