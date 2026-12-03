const orders = [
  { name: "라떼", count: 12 },
  { name: "모카", count: 7 },
  { name: "아메리카노", count: 20 },
  { name: "녹차", count: 3 },
  { name: "에이드", count: 9 },
];
const top3 = [...orders]
  .sort((a, b) => b.count - a.count)
  .slice(0, 3)
  .map((o) => `${o.name} ${o.count}잔`);
console.log(top3);
console.log(orders[0].name);
