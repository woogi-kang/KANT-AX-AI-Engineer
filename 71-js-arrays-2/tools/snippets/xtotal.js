const cart = [
  { name: "아메리카노", price: 4500, qty: 2 },
  { name: "라떼", price: 5000, qty: 1 },
  { name: "모카", price: 5500, qty: 1 },
];
const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
const [priciest] = [...cart].sort((a, b) => b.price - a.price);
console.log(`합계 ${total}원`);
console.log(`가장 비싼 메뉴 ${priciest.name}`);
