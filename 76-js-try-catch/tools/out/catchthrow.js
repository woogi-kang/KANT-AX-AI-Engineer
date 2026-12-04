function orderPrice(price, qty) {
  if (qty < 1) {
    throw new Error("수량은 1 이상이어야 해요");
  }
  console.log("계산해요");
  return price * qty;
}
try {
  const total = orderPrice(5000, 0);
  console.log("합계:", total);
} catch (error) {
  console.log("주문 실패:", error.message);
}
console.log("다음 주문");
