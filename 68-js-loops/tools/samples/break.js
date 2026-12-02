for (let cups = 1; cups <= 10; cups++) {
  if (cups * 4500 > 20000) {
    console.log(`${cups}잔이면 2만 원을 넘어요`);
    break;
  }
  console.log(`${cups}잔: ${cups * 4500}원`);
}
