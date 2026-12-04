const order = { menu: "라떼", qty: 0, discount: 0 };
const qty = order.qty ?? 1;
const discount = order.discount ?? 10;
console.log("수량", qty);
console.log("할인", discount, "%");
console.log(order.size ?? "M");
