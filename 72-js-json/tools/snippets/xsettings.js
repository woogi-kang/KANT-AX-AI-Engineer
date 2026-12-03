const fs = require("fs");
const config = JSON.parse(fs.readFileSync("config.json", "utf8"));
console.log(config.openHour, config.closeHour);
config.closeHour = 21;
fs.writeFileSync("config.json", JSON.stringify(config, null, 2));
console.log("마감 시간을 바꿨어요");
