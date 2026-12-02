const cart = [
  { name: "아메리카노", price: 4500, qty: 2 },
  { name: "라떼", price: 5000, qty: 1 },
  { name: "모카", price: 5500, qty: 1 },
];
let total = 0;
for (const item of cart) {
  total = total + item.price * item.qty;
}
const lines = cart.map((it) => `${it.name} ${it.qty}잔 ${it.price * it.qty}원`);
console.log(lines.join("\n"));
console.log("합계", total);
