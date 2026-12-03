const fs = require("fs");
const text = fs.readFileSync("menus.json", "utf8");
console.log(text);
