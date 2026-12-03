const text = '{"name":"라떼","price":5000}';
const latte = JSON.parse(text);
console.log(latte);
console.log(typeof latte);
console.log(latte.price + 500);
