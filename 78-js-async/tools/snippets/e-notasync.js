function makeCoffee(menu) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(`${menu} 완성`);
    }, 2000);
  });
}

function order() {
  const coffee = await makeCoffee("라떼");
  console.log(coffee, "받아 가세요");
}

order();
