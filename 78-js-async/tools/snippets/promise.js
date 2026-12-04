function makeCoffee(menu) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(`${menu} 완성`);
    }, 2000);
  });
}

const bell = makeCoffee("라떼");
console.log(bell);

setTimeout(() => {
  console.log(bell);
}, 3000);
