function total(...prices) {
  console.log(prices);
  return prices.reduce((sum, p) => sum + p, 0);
}
console.log(total(4500, 5000));
console.log(total(4500, 5000, 5500, 4800));
console.log(total());
