function callBell(number, seconds) {
  setTimeout(() => {
    console.log(`${number}번 진동벨이 울려요`);
  }, seconds * 1000);
}

callBell(12, 3);
callBell(13, 1);
callBell(14, 2);
console.log("주문을 다 받았어요");
