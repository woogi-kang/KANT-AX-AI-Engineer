function menuName(text) {
  try {
    const menu = JSON.parse(text);
    return menu.name;
  } catch (error) {
    return "기본 메뉴";
  } finally {
    console.log("읽기 끝");
  }
}
console.log(menuName('{"name": "라떼"}'));
console.log(menuName("{name: 라떼}"));
