class Menu {
  constructor(name, price, stock) {
    this.name = name;
    this.price = price;
    this.stock = stock;
  }

  sell(qty) {
    if (qty > this.stock) {
      console.log(`${this.name} 재고가 모자라요 (남은 ${this.stock}잔)`);
      return;
    }
    this.stock -= qty;
    console.log(`${this.name} ${qty}잔 팔았어요, 남은 ${this.stock}잔`);
  }
}

const latte = new Menu("라떼", 5000, 5);
latte.sell(2);
latte.sell(4);
console.log(latte.stock);
