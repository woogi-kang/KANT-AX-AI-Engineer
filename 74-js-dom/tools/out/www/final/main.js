const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];

const menuList = document.querySelector("#menu");

for (const m of menus) {
  const li = document.createElement("li");
  li.textContent = `${m.name} ${m.price}원`;
  if (m.soldOut) {
    li.classList.add("soldout");
  }
  menuList.append(li);
}

const ready = menus.filter((m) => !m.soldOut);
const sold = menus.filter((m) => m.soldOut);
const count = document.querySelector("#count");
count.textContent = `주문 가능 ${ready.length}개 · 품절 ${sold.length}개`;

const pick = menus[2];
const today = document.querySelector("#today");
today.textContent = `오늘의 메뉴: ${pick.name} ${pick.price}원`;
