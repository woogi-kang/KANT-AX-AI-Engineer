function brew(menu, seconds) {
  setTimeout(() => {
    console.log(`${menu} 나왔어요`);
  }, seconds * 1000);
}

console.log("1번 손님 주문: 라떼");
brew("라떼", 3);
console.log("1번 손님, 라떼 받아 가세요");
console.log("2번 손님 주문: 아메리카노");
