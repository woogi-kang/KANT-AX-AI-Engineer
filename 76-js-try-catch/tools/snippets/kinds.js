const menu = { name: "라떼" };
try {
  JSON.parse("");
} catch (error) {
  console.log(error.name, "|", error.message);
}
try {
  console.log(menu.size.length);
} catch (error) {
  console.log(error.name, "|", error.message);
}
try {
  console.log(price);
} catch (error) {
  console.log(error.name, "|", error.message);
}
