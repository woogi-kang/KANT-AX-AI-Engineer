function makeCoffee(menu) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(`${menu} 완성`);
    }, 2000);
  });
}

async function order() {
  const coffee = makeCoffee("라떼");
  console.log(`${coffee} 받아 가세요`);
}

order();
