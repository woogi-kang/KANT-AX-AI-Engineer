function step(seconds, text, next) {
  setTimeout(() => {
    console.log(text);
    next();
  }, seconds * 1000);
}

step(1, "라떼 주문 접수", () => {
  step(2, "라떼 제조 완료", () => {
    step(1, "12번 진동벨이 울려요", () => {
      console.log("픽업 완료");
    });
  });
});
