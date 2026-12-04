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

makeCoffee("딸기라떼").then((coffee) => {
  console.log(coffee, "받아 가세요");
});
console.log("다음 손님 받을게요");
