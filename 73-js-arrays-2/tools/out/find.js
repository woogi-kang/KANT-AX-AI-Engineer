const cart = [
  { name: "아메리카노", price: 4500 },
  { name: "라떼", price: 5000 },
  { name: "모카", price: 5500 },
];
console.log(cart.find((m) => m.price >= 5000));
console.log(cart.filter((m) => m.price >= 5000));
console.log(cart.find((m) => m.price >= 9000));
