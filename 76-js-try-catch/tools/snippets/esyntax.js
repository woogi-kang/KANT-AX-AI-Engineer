console.log("우리 카페 프로그램을 켜요");
try {
  const config = JSON.parse('{"shop": "우리 카페"}');
  console.log(config.shop);
catch (error) {
  console.log("설정 파일이 깨졌어요");
}
