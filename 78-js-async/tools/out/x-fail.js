function makeCoffee(menu) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (menu === "딸기라떼") {
        reject(new Error(`${menu} 재료가 떨어졌어요`));
      } else {
        resolve(`${menu} 완성`);
      }
    }, 2000);
  });
}

const orders = [
  { bell: 12, menu: "라떼" },
  { bell: 13, menu: "딸기라떼" },
  { bell: 14, menu: "아메리카노" },
];

async function run() {
  for (const order of orders) {
    try {
      const coffee = await makeCoffee(order.menu);
      console.log(`${order.bell}번: ${coffee}`);
    } catch (error) {
      console.log(`${order.bell}번: ${error.message}. 다른 메뉴를 골라 주세요`);
    } finally {
      console.log(`${order.bell}번 진동벨 반납`);
    }
  }
  console.log("오늘 주문 끝");
}

run();
