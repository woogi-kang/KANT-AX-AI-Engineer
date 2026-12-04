const text = '{"shop": "우리 카페",}';
try {
  const config = JSON.parse(text);
  console.log("가게 이름:", config.shop);
} catch (error) {
  console.log("설정이 깨져서 건너뛰어요");
}
console.log("주문을 받아요");
