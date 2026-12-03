const prices = [4500, 5000, 5500];
const total = prices.reduce((sum, p) => sum + p, 0);
console.log(total);
