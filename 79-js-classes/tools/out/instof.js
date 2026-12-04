class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
}

class Drink extends Menu {
  constructor(name, price, hot) {
    super(name, price);
    this.hot = hot;
  }
}

const cake = new Menu("치즈케이크", 6000);
const latte = new Drink("라떼", 5000, true);
console.log(latte instanceof Drink);
console.log(latte instanceof Menu);
console.log(cake instanceof Drink);
