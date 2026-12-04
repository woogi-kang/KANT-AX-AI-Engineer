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

async function order(menu) {
  try {
    const coffee = await makeCoffee(menu);
    console.log(coffee, "받아 가세요");
  } catch (error) {
    console.log("실패:", error.message);
  } finally {
    console.log("진동벨 반납");
  }
}

order("딸기라떼");
