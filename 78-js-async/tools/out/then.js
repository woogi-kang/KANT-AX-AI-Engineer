function makeCoffee(menu) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(`${menu} 완성`);
    }, 2000);
  });
}

makeCoffee("라떼").then((coffee) => {
  console.log(coffee, "받아 가세요");
});
console.log("다음 손님 받을게요");
