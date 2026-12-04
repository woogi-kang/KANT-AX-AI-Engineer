function step(seconds, text) {
  return new Promise((resolve) => {
    setTimeout(() => {
      console.log(text);
      resolve();
    }, seconds * 1000);
  });
}

async function serve(bell, menu, seconds) {
  await step(1, `${bell}번 ${menu} 주문 접수`);
  await step(seconds, `${bell}번 ${menu} 제조 완료`);
  await step(1, `${bell}번 진동벨이 울려요`);
}

serve(12, "라떼", 3);
serve(13, "아메리카노", 1);
