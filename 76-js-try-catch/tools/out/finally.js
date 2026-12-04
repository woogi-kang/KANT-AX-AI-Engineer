function loadMenu(text) {
  try {
    const menu = JSON.parse(text);
    console.log("메뉴:", menu.name);
  } catch (error) {
    console.log("못 읽었어요:", error.message);
  } finally {
    console.log("읽기 끝");
  }
}
loadMenu('{"name": "라떼"}');
loadMenu("");
