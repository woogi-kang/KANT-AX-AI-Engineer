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
const sum = latte.total(3);
console.log(sum);
console.log(latte.total(2) + 4500);
