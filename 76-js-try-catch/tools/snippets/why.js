const fs = require("fs");
console.log("우리 카페 프로그램을 켜요");
const text = fs.readFileSync("config.json", "utf8");
const config = JSON.parse(text);
console.log("영업 시간:", config.openHour, "~", config.closeHour);
console.log("주문을 받아요");
