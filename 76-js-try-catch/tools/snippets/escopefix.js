const fs = require("fs");
let cart = [];
try {
  const text = fs.readFileSync("cart.json", "utf8");
  cart = JSON.parse(text);
} catch (error) {
  console.log("장바구니 파일이 없어요");
}
console.log(cart.length);
