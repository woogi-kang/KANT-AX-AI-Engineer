const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];
const ready = menus.filter((m) => !m.soldOut);
const names = ready.map((m) => m.name);
console.log(names);
console.log(`주문 가능 ${names.length}개`);
