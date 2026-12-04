class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  line() {
    return `${this.name} ${this.price}원`;
  }
}

class Drink extends Menu {
  constructor(name, price, hot) {
    super(name, price);
    this.hot = hot;
  }

  line() {
    return `${super.line()} (${this.hot ? "HOT" : "ICE"})`;
  }
}

const board = [
  new Drink("아메리카노", 4500, true),
  new Drink("아이스티", 4000, false),
  new Menu("치즈케이크", 6000),
];
for (const m of board) {
  console.log(m.line());
}
console.log(board.filter((m) => m instanceof Drink).length);
