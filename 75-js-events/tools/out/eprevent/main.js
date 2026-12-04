const form = document.querySelector("#order");
const result = document.querySelector("#result");

form.addEventListener("submit", (event) => {
  event.preventdefault();
  result.textContent = "주문 받았어요";
});
