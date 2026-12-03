const text =
  '[{"name":"아메리카노","price":4500},{"name":"라떼","price":5000},{"name":"모카","price":5500}]';
const menus = JSON.parse(text);
console.log(menus.length);
console.log(menus[1].name);
const names = menus.filter((m) => m.price >= 5000).map((m) => m.name);
console.log(names);
