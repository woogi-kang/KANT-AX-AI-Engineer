function orderPrice(price, qty) {
  if (qty < 1) {
    throw "수량은 1 이상이어야 해요";
  }
  return price * qty;
}
try {
  orderPrice(5000, 0);
} catch (error) {
  console.log("주문 실패:", error.message);
}
