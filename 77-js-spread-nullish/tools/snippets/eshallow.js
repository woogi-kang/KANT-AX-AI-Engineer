const base = { menu: "라떼", extra: { syrup: 0 } };
const mine = { ...base };
mine.extra.syrup = 2;
console.log(mine.extra);
console.log(base.extra);
