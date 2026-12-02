const orders = ["라떼", "아메리카노", "라떼", "모카", "라떼"];
const counts = {};
for (const name of orders) {
  if (name in counts) {
    counts[name] = counts[name] + 1;
  } else {
    counts[name] = 1;
  }
}
console.log(counts);
console.log(counts["라떼"]);
