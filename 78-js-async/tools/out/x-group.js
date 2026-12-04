function makeCoffee(menu, seconds) {
  return new Promise((resolve) => {
    setTimeout(() => {
      console.log(`  ${menu} 완성 (${seconds}초)`);
      resolve(menu);
    }, seconds * 1000);
  });
}

async function groupOrder() {
  console.log("단체 주문 세 잔 시작");
  const cups = await Promise.all([
    makeCoffee("라떼", 3),
    makeCoffee("아메리카노", 1),
    makeCoffee("바닐라라떼", 2),
  ]);
  console.log("한 번에 내보내요:", cups.join(", "));
}

groupOrder();
