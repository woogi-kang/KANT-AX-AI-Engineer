function step(seconds, text) {
  return new Promise((resolve) => {
    setTimeout(() => {
      console.log(text);
      resolve();
    }, seconds * 1000);
  });
}

step(1, "라떼 주문 접수")
  .then(() => step(2, "라떼 제조 완료"))
  .then(() => step(1, "12번 진동벨이 울려요"))
  .then(() => console.log("픽업 완료"));
