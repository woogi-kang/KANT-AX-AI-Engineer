const day = "토";
const hour = 9;
const weekend = day === "토" || day === "일";
const open = weekend ? 10 : 8;
if (hour >= open && hour < 22) {
  console.log("지금 주문할 수 있어요");
} else {
  console.log("지금은 문을 닫았어요", open + "시에 열어요");
}
