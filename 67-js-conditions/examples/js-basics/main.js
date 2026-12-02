const price = 4500;
const qty = 12;
const size = "L";
const coupon = "WELCOME";
let total = price * qty;
switch (size) {
  case "M":
    total += 500 * qty;
    break;
  case "L":
    total += 1000 * qty;
    break;
}
if (qty >= 10) {
  total *= 0.9;
}
if (coupon) {
  total -= 1000;
}
console.log("합계", total);
