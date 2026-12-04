const base = { menu: "라떼", size: "M", shot: 1, milk: "우유" };
const custom = { size: "L", milk: "귀리" };
const order = { ...base, ...custom };
console.log(order);
console.log(base);
