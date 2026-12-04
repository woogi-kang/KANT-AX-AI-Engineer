const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];

const pick = menus[3];
const today = document.querySelector("#today");
today.textContent = `오늘의 메뉴: ${pick.name} ${pick.price}원`;
