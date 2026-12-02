for (let hour = 9; hour < 18; hour++) {
  if (hour === 12) {
    console.log(`${hour}시 점심시간`);
    continue;
  }
  if (hour >= 14 && hour < 16) {
    console.log(`${hour}시 예약 마감`);
  } else {
    console.log(`${hour}시 예약 가능`);
  }
}
