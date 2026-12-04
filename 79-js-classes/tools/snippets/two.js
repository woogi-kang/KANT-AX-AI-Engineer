class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
}

const a = new Menu("라떼", 5000);
const b = new Menu("라떼", 5000);
b.price = 5500;
console.log(a.price);
console.log(b.price);
console.log(a === b);
