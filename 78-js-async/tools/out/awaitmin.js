function makeCoffee(menu) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(`${menu} 완성`);
    }, 2000);
  });
}

async function order() {
  console.log("라떼 주문했어요");
  const coffee = await makeCoffee("라떼");
  console.log(coffee, "받아 가세요");
}

order();
console.log("다음 손님 받을게요");
