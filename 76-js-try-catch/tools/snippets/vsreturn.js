function orderPrice(price, qty) {
  if (qty < 1) {
    return -1;
  }
  return price * qty;
}
let total = 0;
total += orderPrice(5000, 2);
total += orderPrice(4500, 0);
console.log("합계:", total);
