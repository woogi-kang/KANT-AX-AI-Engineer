class Menu {
  constructor(name, price, size = "M") {
    this.name = name;
    this.price = price;
    this.size = size;
    this.sold = 0;
  }
}

const a = new Menu("라떼", 5000);
const b = new Menu("라떼", 5500, "L");
console.log(a);
console.log(b);
