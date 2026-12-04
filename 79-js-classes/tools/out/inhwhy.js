class Drink {
  constructor(name, price, hot) {
    this.name = name;
    this.price = price;
    this.hot = hot;
  }
}

class Dessert {
  constructor(name, price, pieces) {
    this.name = name;
    this.price = price;
    this.pieces = pieces;
  }
}

console.log(new Drink("라떼", 5000, true));
console.log(new Dessert("마카롱", 6000, 3));
