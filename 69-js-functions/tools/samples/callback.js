function repeat(n, action) {
  for (let i = 1; i <= n; i++) {
    action(i);
  }
}

repeat(3, (i) => console.log(`${i}번 손님 주문 받았어요`));
