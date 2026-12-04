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

async function order() {
  try {
    makeCoffee("딸기라떼");
  } catch (error) {
    console.log("실패:", error.message);
  }
  console.log("주문 처리 끝");
}

order();
