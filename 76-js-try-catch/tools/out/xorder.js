const prices = { 아메리카노: 4500, 라떼: 5000 };
function orderPrice(name, qty) {
  if (!(name in prices)) {
    throw new Error(`${name}는 메뉴에 없어요`);
  }
  if (qty < 1) {
    throw new Error(`${name} 수량은 1 이상이어야 해요`);
  }
  return prices[name] * qty;
}
const orders = [
  ["라떼", 2],
  ["모카", 1],
  ["라떼", 0],
  ["아메리카노", 3],
];
let total = 0;
for (const [name, qty] of orders) {
  try {
    total += orderPrice(name, qty);
    console.log("받았어요:", name, qty);
  } catch (error) {
    console.log("못 받았어요:", error.message);
  }
}
console.log("합계:", total);
