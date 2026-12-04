function orderPrice(price, qty) {
  if (qty < 1) {
    throw new Error("수량은 1 이상이어야 해요");
  }
  return price * qty;
}
console.log(orderPrice(5000, 2));
console.log(orderPrice(5000, 0));
console.log("다음 주문");
