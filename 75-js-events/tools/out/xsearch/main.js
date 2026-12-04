const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];
const searchInput = document.querySelector("#search");
const found = document.querySelector("#found");
const list = document.querySelector("#menu");

function show(items) {
  list.textContent = "";
  for (const m of items) {
    const li = document.createElement("li");
    li.textContent = `${m.name} ${m.price}원`;
    if (m.soldOut) {
      li.classList.add("soldout");
    }
    list.append(li);
  }
  found.textContent = `${items.length}개`;
}

searchInput.addEventListener("input", () => {
  const word = searchInput.value;
  show(menus.filter((m) => m.name.includes(word)));
});

show(menus);
