function hello() {
  return "어서 오세요";
}

console.log(hello());
console.log(hello);
console.log(typeof hello);

const greet = hello;
console.log(greet());
