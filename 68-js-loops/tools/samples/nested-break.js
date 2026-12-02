for (let row = 1; row <= 4; row++) {
  let line = "";
  for (let i = 1; i <= 5; i++) {
    if (i > row) {
      break;
    }
    line += "☕";
  }
  console.log(`${row}줄: ${line}`);
}
