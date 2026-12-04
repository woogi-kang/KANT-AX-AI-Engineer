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

makeCoffee("라떼")
  .then((coffee) => console.log(coffee, "받아 가세요"))
  .catch((error) => console.log("실패:", error.message))
  .finally(() => console.log("12번 진동벨 반납"));

makeCoffee("딸기라떼")
  .then((coffee) => console.log(coffee, "받아 가세요"))
  .catch((error) => console.log("실패:", error.message))
  .finally(() => console.log("13번 진동벨 반납"));
