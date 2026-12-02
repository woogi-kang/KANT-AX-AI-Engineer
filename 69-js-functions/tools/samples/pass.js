const add = (a, b) => a + b;
const sub = (a, b) => a - b;

function calc(a, b, op) {
  return op(a, b);
}

console.log(calc(10, 4, add));
console.log(calc(10, 4, sub));
