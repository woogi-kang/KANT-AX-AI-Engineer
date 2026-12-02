let money = 3000;
while (money >= 4500) {
  console.log("while: 한 잔 샀어요");
  money -= 4500;
}
do {
  console.log("do...while: 한 잔 샀어요");
  money -= 4500;
} while (money >= 4500);
