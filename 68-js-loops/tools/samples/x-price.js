const price = 4500;
for (let cups = 1; cups <= 6; cups++) {
  let total = price * cups;
  if (cups >= 4) {
    total = total * 0.9;
  }
  console.log(`${cups}잔: ${total}원`);
}
