const texts = ['{"name": "라떼"}', "{name: 모카}", '{"name": "아메리카노"}'];
try {
  for (const text of texts) {
    const menu = JSON.parse(text);
    console.log("메뉴:", menu.name);
  }
} catch (error) {
  console.log("멈췄어요:", error.name);
}
console.log("끝");
