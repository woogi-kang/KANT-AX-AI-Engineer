function step(seconds, text) {
  return new Promise((resolve) => {
    setTimeout(() => {
      console.log(text);
      resolve();
    }, seconds * 1000);
  });
}

async function serve() {
  await step(1, "라떼 주문 접수");
  await step(2, "라떼 제조 완료");
  await step(1, "12번 진동벨이 울려요");
  console.log("픽업 완료");
}

serve();
