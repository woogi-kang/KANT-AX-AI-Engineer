const latte = { name: "라떼", price: 5000 };
console.log("price" in latte);
console.log("size" in latte);
console.log(Object.keys(latte));
console.log(Object.values(latte));
console.log(Object.entries(latte));
console.log(Object.entries(latte)[0]);
