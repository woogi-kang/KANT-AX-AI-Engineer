const menu = { americano: 4500, latte: 5000, mocha: 5500 };
for (const [name, price] of Object.entries(menu)) {
  console.log(name, price);
}
