function total(...prices) {
  return prices.reduce((sum, p) => sum + p, 0);
}
const cart = [4500, 5000, 5500];
console.log(total(...cart));
console.log(total(cart));
