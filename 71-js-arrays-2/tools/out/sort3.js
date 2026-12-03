const prices = [5000, 4500, 10000, 900];
prices.sort((a, b) => a - b);
console.log(prices);
prices.sort((a, b) => b - a);
console.log(prices);
