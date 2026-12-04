function brew(menu, seconds) {
  const end = Date.now() + seconds * 1000;
  while (Date.now() < end) {} // 다 될 때까지 여기서 기다려요
  console.log(`${menu} 나왔어요`);
}

console.log("1번 손님 주문: 라떼");
brew("라떼", 3);
console.log("2번 손님 주문: 아메리카노");
brew("아메리카노", 2);
console.log("3번 손님 주문 받았어요");
