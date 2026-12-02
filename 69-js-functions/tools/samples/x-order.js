function orderPrice(menu, qty = 1, size = "M") {
  let price = 0;
  if (menu === "아메리카노") {
    price = 4500;
  } else if (menu === "라떼") {
    price = 5000;
  }
  if (size === "L") {
    price = price + 500;
  }
  return price * qty;
}

console.log(orderPrice("아메리카노"));
console.log(orderPrice("라떼", 2));
console.log(orderPrice("라떼", 2, "L"));
console.log(orderPrice("아메리카노") + orderPrice("라떼", 2, "L"));
