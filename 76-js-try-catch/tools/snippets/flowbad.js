const text = '{"shop": "우리 카페",}';
console.log("1. 읽기 시작");
try {
  const config = JSON.parse(text);
  console.log("2. 가게 이름:", config.shop);
} catch (error) {
  console.log("3. catch로 왔어요");
}
console.log("4. try 다음 줄");
