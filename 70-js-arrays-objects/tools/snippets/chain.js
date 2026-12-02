const prices = [4500, 5000, 6500, 3000];
const result = prices.filter((p) => p >= 5000).map((p) => p + 500);
console.log(result);
