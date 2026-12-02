const latte = { name: "라떼", price: 5000 };
console.log(latte.name);
console.log(latte["price"]);
latte.price = 5500;
latte.size = "L";
delete latte.name;
console.log(latte);
console.log("price" in latte);
console.log(Object.keys(latte));
