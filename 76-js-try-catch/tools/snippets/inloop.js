const texts = ['{"name": "라떼"}', "{name: 모카}", '{"name": "아메리카노"}'];
for (const text of texts) {
  try {
    const menu = JSON.parse(text);
    console.log("메뉴:", menu.name);
  } catch (error) {
    console.log("건너뛰어요:", text);
  }
}
console.log("끝");
