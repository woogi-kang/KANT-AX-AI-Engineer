const base = { menu: "라떼", size: "M", shot: 1 };
const a = { ...base, size: "L" };
const b = { size: "L", ...base };
const c = { ...base, ice: true };
console.log(a);
console.log(b);
console.log(c);
