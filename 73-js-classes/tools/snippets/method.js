class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  intro() {
    console.log(`${this.name}는 ${this.price}원이에요`);
  }
}

const a = new Menu("아메리카노", 4500);
const b = new Menu("라떼", 5000);
a.intro();
b.intro();
