const base = { size: "M", shot: 1, milk: "우유" };
const requests = [
  { menu: "라떼" },
  { menu: "라떼", size: "L", milk: "귀리" },
  { menu: "모카", shot: 2 },
];
const orders = requests.map((r) => ({ ...base, ...r }));
for (const o of orders) {
  console.log(`${o.menu} ${o.size} 샷${o.shot} ${o.milk}`);
}
