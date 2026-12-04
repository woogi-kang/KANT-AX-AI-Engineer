class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  intro() {
    console.log(`${this.name}는 ${this.price}원이에요`);
  }
}

class Drink extends Menu {
  constructor(name, price, hot) {
    super(name, price);
    this.hot = hot;
  }
}

const latte = new Drink("라떼", 5000, true);
console.log(latte);
latte.intro();
