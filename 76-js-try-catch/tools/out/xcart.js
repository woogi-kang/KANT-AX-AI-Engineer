const fs = require("fs");
let cart = [];
try {
  cart = JSON.parse(fs.readFileSync("cart.json", "utf8"));
  console.log("장바구니를 이어서 써요");
} catch (error) {
  console.log("새 장바구니로 시작해요");
  console.log(error.message);
}
cart.push({ name: "라떼", qty: 1 });
fs.writeFileSync("cart.json", JSON.stringify(cart, null, 2));
console.log(`담은 메뉴 ${cart.length}개`);
