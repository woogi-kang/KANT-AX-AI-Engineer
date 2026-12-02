const total = (price, qty) => {
  return price * qty;
};

const total2 = (price, qty) => price * qty;

console.log(total(4500, 2));
console.log(total2(4500, 2));
