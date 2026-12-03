const menu = {
  name: "라떼",
  price: 5000,
  size: undefined,
  order: () => "주문했어요",
};
console.log(menu.order());
console.log(JSON.stringify(menu));
console.log(JSON.stringify([1, undefined, NaN]));
