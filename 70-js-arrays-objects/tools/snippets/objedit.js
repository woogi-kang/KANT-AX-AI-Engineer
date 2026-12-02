const latte = { name: "라떼", price: 5000 };
latte.price = 5500;
latte.size = "L";
delete latte.name;
console.log(latte);
