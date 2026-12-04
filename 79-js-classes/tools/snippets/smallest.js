class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
}

const latte = new Menu("라떼", 5000);
console.log(latte);
console.log(latte.name);
