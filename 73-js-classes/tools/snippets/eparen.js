class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  total(qty) {
    return this.price * qty;
  }
}

const latte = new Menu("라떼", 5000);
console.log(latte.total);
console.log(latte.total(2));
