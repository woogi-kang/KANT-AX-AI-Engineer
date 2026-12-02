function totalLog(price, qty) {
  console.log(price * qty);
}

function totalReturn(price, qty) {
  return price * qty;
}

const a = totalLog(4500, 2);
const b = totalReturn(4500, 2);
console.log("a:", a);
console.log("b:", b);
