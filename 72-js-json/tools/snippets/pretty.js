const order = {
  menu: "라떼",
  qty: 2,
  hot: true,
  memo: null,
  options: ["샷 추가", "시럽"],
};
console.log(JSON.stringify(order));
console.log(JSON.stringify(order, null, 2));
