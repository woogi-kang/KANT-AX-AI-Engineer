const order = { qty: 0 };
const qty = order.qty || order.count ?? 1;
console.log(qty);
