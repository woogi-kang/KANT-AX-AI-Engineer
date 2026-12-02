let money = 10000;
let cups = 0;
while (money >= 4500) {
  money -= 4500;
  cups++;
}
console.log(`${cups}잔, 남은 돈 ${money}원`);
