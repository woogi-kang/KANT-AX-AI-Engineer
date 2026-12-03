class Bread {
  constructor(flavor, price) {
    this.flavor = flavor;
    this.price = price;
  }

  intro() {
    console.log(this.flavor, "붕어빵", this.price, "원");
  }
}

const a = new Bread("팥", 1000);
a.intro();
console.log(a);
