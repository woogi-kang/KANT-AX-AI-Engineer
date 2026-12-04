const text = '{"shop": "우리 카페"}';
try {
  const config = JSON.prase(text);
  console.log(config.shop);
} catch (error) {
  console.log("못 읽었어요:", error.message);
}
