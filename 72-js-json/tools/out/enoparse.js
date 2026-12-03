const text = '{"name":"라떼","price":5000}';
console.log(text.price);
console.log(text.price + 500);
console.log(JSON.parse(text).price + 500);
