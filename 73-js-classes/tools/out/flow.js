class Menu {
  constructor(name, price) {
    console.log("constructor 실행:", name);
    this.name = name;
    this.price = price;
  }
}

const a = new Menu("아메리카노", 4500);
const b = new Menu("라떼", 5000);
console.log(a);
console.log(b);
