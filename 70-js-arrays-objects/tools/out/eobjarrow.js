const prices = [4500, 5000];
const wrong = prices.map((p) => {
  price: p;
});
console.log(wrong);
const right = prices.map((p) => ({ price: p }));
console.log(right);
