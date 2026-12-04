function makeCoffee(menu) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(`${menu} 완성`);
    }, 2000);
  });
}

async function main() {
  const a = await makeCoffee("라떼");
  const b = await makeCoffee("아메리카노");
  console.log("한 잔씩:", a, b);

  const [c, d] = await Promise.all([
    makeCoffee("라떼"),
    makeCoffee("아메리카노"),
  ]);
  console.log("동시에:", c, d);
}

main();
