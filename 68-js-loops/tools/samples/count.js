let count = 0;
for (let n = 1; n <= 30; n++) {
  if (n % 3 === 0) {
    count++;
  }
}
console.log(`3의 배수는 ${count}개`);
