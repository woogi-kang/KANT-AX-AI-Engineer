const prices = [4500, 5000, 6500, 3000];
const up = prices.map((p) => {
  p + 500;
});
console.log(up);
const fixed = prices.map((p) => {
  return p + 500;
});
console.log(fixed);
