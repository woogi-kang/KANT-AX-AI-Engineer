for (let day = 1; day <= 7; day++) {
  switch (day) {
    case 1:
      console.log(`${day}일 월요일: 쉬어요`);
      break;
    case 6:
    case 7:
      console.log(`${day}일 주말: 10시~20시`);
      break;
    default:
      console.log(`${day}일 평일: 8시~18시`);
  }
}
console.log("이번 주 안내 끝");
