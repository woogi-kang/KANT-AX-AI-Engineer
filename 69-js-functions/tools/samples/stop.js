function checkStock(stock) {
  if (stock === 0) {
    return "품절";
  }
  return "주문 가능";
  console.log("여기는 실행되지 않아요");
}

console.log(checkStock(0));
console.log(checkStock(5));
