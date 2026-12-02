const prices = [4500, 5000, 6500, 3000];
for (const price of prices) {
  console.log(price);
}
const up = prices.map((p) => p + 500);
console.log(up);
const big = prices.filter((p) => p >= 5000);
console.log(big);
