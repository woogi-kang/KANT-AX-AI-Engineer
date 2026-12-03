class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
}

class Cart {
  constructor() {
    this.items = [];
  }

  add(menu, qty) {
    this.items.push({ menu: menu, qty: qty });
  }

  total() {
    let sum = 0;
    for (const it of this.items) {
      sum += it.menu.price * it.qty;
    }
    return sum;
  }
}

const cart = new Cart();
cart.add(new Menu("아메리카노", 4500), 2);
cart.add(new Menu("라떼", 5000), 1);
console.log(cart.items.length);
console.log(cart.total());
