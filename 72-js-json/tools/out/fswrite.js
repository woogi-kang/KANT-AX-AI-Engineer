const fs = require("fs");
const menu = { name: "라떼", price: 5000, hot: true };
fs.writeFileSync("menu.json", JSON.stringify(menu, null, 2));
console.log("menu.json에 저장했어요");
