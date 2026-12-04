const fs = require("fs");
let config = { shop: "우리 카페", openHour: 9, closeHour: 21 };
try {
  const text = fs.readFileSync("config.json", "utf8");
  config = JSON.parse(text);
} catch (error) {
  console.log("설정을 못 읽어서 기본 설정으로 켜요");
  console.log("까닭:", error.message);
}
console.log(`${config.shop} ${config.openHour}시 ~ ${config.closeHour}시`);
console.log("주문을 받아요");
