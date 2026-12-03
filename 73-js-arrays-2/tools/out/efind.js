const cart = [{ name: "라떼", price: 5000 }];
const hit = cart.find((item) => item.name === "녹차");
console.log(hit);
console.log(hit.price);
