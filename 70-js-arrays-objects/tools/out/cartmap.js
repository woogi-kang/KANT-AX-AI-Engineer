const cart = [
  { name: "아메리카노", price: 4500, qty: 2 },
  { name: "라떼", price: 5000, qty: 1 },
  { name: "모카", price: 5500, qty: 1 },
];
const names = cart.map((item) => item.name);
console.log(names);
const cheap = cart.filter((item) => item.price < 5000);
console.log(cheap);
console.log(cheap[0].name);
