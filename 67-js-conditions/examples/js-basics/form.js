const qtyText = "3";
const qty = Number(qtyText);
if (!qtyText) {
  console.log("수량을 적어 주세요");
} else if (qty > 0) {
  console.log("주문 수량", qty);
} else {
  console.log("숫자로 적어 주세요");
}
