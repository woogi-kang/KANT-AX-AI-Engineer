const fs = require("fs");
const data = JSON.parse(fs.readFileSync("orders.json", "utf8"));
console.log(data.shop);
let total = 0;
for (const o of data.orders) {
  total = total + o.price * o.qty;
}
console.log(`주문 ${data.orders.length}건`);
console.log(`합계 ${total}원`);
