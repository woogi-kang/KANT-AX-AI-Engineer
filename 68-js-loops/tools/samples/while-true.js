let stamps = 0;
let day = 0;
while (true) {
  day++;
  stamps += 3;
  if (stamps >= 10) {
    break;
  }
}
console.log(`${day}일째에 도장 ${stamps}개`);
