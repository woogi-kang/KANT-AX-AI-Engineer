const menus = ["아메리카노", "라떼", "모카", "녹차"];
const size = 3;
for (let page = 1; page <= 2; page++) {
  const start = (page - 1) * size;
  console.log(page, menus.slice(start, start + size));
}
