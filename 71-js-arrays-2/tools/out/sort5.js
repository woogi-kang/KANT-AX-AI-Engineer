const prices = [5000, 4500, 900];
const sorted = prices.sort((a, b) => a - b);
console.log(prices);
console.log(sorted === prices);
const keep = [5000, 4500, 900];
const copy = keep.slice().sort((a, b) => a - b);
console.log(keep);
console.log(copy);
