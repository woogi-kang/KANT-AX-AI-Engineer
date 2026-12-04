function pay(coupon, ...prices) {
  const sum = prices.reduce((s, p) => s + p, 0);
  const rate = coupon?.rate ?? 0;
  return sum - (sum * rate) / 100;
}
console.log(pay({ rate: 10 }, 4500, 5000));
console.log(pay({ rate: 0 }, 4500, 5000));
console.log(pay(null, 4500, 5000, 5500));
