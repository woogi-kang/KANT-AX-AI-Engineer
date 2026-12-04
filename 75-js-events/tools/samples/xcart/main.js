const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];
const cart = [];
const itemsText = document.querySelector("#items");
const totalText = document.querySelector("#total");

function render() {
  const names = cart.map((m) => m.name);
  const total = cart.reduce((sum, m) => sum + m.price, 0);
  itemsText.textContent = `담은 메뉴: ${cart.length ? names.join(", ") : "없음"}`;
  totalText.textContent = `합계: ${total}원`;
}

for (const button of document.querySelectorAll(".add")) {
  button.addEventListener("click", (event) => {
    const menu = menus.find((m) => m.name === event.target.textContent);
    cart.push(menu);
    render();
  });
}

document.querySelector("#undo").addEventListener("click", () => {
  cart.pop();
  render();
});
