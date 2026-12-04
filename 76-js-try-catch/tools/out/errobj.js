try {
  JSON.parse("{'shop': '우리 카페'}");
} catch (error) {
  console.log(typeof error);
  console.log(error.name);
  console.log(error.message);
  console.log(error);
}
