function brew(menu) {
  setTimeout(() => {
    return `${menu} 완성`;
  }, 2000);
}

const coffee = brew("라떼");
console.log("받은 커피:", coffee);
