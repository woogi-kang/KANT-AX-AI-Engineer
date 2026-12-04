class StampCard {
  constructor(owner) {
    this.owner = owner;
    this.stamps = 0;
  }

  stamp() {
    this.stamps += 1;
    if (this.stamps === 10) {
      console.log(`${this.owner}님, 무료 음료 쿠폰이 나왔어요`);
      this.stamps = 0;
    }
  }
}

const card = new StampCard("하늘");
for (let i = 0; i < 12; i++) {
  card.stamp();
}
console.log(card.stamps);
