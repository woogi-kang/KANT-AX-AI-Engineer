const fs = require("fs");
console.log("파일이 있나요?", fs.existsSync("config.json"));
const text = fs.readFileSync("config.json", "utf8");
console.log("글자가 몇 개?", text.length);
const config = JSON.parse(text);
console.log("주문을 받아요");
