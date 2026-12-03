class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  intro() {
    console.log(`${this.name}는 ${this.price}원이에요`);
  }
}

const menus = [
  new Menu("아메리카노", 4500),
  new Menu("라떼", 5000),
  new Menu("모카", 5500),
];
for (const m of menus) {
  m.intro();
}
console.log(menus.filter((m) => m.price < 5000));
console.log(menus.map((m) => m.name));
