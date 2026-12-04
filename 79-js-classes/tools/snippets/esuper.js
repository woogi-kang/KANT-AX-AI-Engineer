class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
}

class Drink extends Menu {
  constructor(name, price, hot) {
    this.hot = hot;
  }
}

const latte = new Drink("라떼", 5000, true);
console.log(latte);
