const base = { menu: "라떼", size: "M", shot: 1 };
const myOrder = { ...base };
myOrder.size = "L";
console.log(myOrder);
console.log(base);
