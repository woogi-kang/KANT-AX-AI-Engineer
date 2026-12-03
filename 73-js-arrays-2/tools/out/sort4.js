const cart = [
  { name: "모카", price: 5500 },
  { name: "아메리카노", price: 4500 },
  { name: "라떼", price: 5000 },
];
cart.sort((a, b) => a.price - b.price);
console.log(cart.map((item) => item.name));
