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

  intro() {
    super.intro();
    console.log(this.hot ? "  따뜻하게 나가요" : "  차갑게 나가요");
  }
}

const cake = new Menu("치즈케이크", 6000);
const latte = new Drink("라떼", 5000, true);
const tea = new Drink("아이스티", 4000, false);
cake.intro();
latte.intro();
tea.intro();
