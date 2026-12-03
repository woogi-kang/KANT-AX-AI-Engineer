const cart = [
  { name: "아메리카노", price: 4500, qty: 2 },
  { name: "라떼", price: 5000, qty: 1 },
];
for (const { name, qty } of cart) {
  console.log(`${name} ${qty}잔`);
}
