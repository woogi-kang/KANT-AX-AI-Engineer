const fs = require("fs");
let cart = [];
if (fs.existsSync("cart.json")) {
  cart = JSON.parse(fs.readFileSync("cart.json", "utf8"));
}
cart.push({ name: "라떼", qty: 1 });
fs.writeFileSync("cart.json", JSON.stringify(cart));
console.log(`장바구니 ${cart.length}개`);
