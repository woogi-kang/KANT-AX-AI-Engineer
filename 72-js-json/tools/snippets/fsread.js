const fs = require("fs");
const text = fs.readFileSync("menu.json", "utf8");
console.log(typeof text);
const menu = JSON.parse(text);
console.log(menu.name, menu.price);
