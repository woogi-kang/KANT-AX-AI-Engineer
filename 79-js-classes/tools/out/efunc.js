class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  function intro() {
    console.log(this.name);
  }
}

const latte = new Menu("라떼", 5000);
latte.intro();
