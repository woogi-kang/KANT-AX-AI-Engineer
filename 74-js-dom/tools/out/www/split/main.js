const menus = [
  { name: "아메리카노", price: 4500 },
  { name: "라떼", price: 5500 },
  { name: "모카", price: 5500 },
];
const menuList = document.querySelector("#menu");
for (const m of menus) {
  const li = document.createElement("li");
  li.textContent = `${m.name} ${m.price}원`;
  menuList.append(li);
}
