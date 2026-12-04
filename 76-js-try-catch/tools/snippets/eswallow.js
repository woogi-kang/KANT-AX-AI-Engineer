const text = '{"shop": "우리 카페"}';
try {
  const config = JSON.prase(text);
  console.log(config.shop);
} catch (error) {
  console.log("설정 파일이 깨졌어요");
}
