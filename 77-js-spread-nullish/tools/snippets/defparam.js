function order(menu, qty = 1) {
  return `${menu} ${qty}잔`;
}
console.log(order("라떼"));
console.log(order("라떼", undefined));
console.log(order("라떼", null));
console.log(order("라떼", null ?? 1));
