class Animal {
  constructor(name) {
    this.name = name;
  }

  speak() {
    console.log(`${this.name}가 소리를 내요`);
  }
}

class Dog extends Animal {
  constructor(name, breed) {
    super(name);
    this.breed = breed;
  }

  speak() {
    console.log(`${this.name}가 멍멍 짖어요`);
  }
}

const d = new Dog("초코", "푸들");
d.speak();
console.log(d instanceof Animal);
