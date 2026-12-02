// 66 JS 시작과 값: 우리 카페 주문 한 건을 값으로 적어 봐요
const shop = "우리 카페";
const menu = "아메리카노";
let size = "l";
const price = 4500;
const memo = "얼음 적게, 시럽 추가";
const phone = null; // 손님이 번호를 알려 주지 않았어요
let point; // 아직 정하지 않았어요

size = size.toUpperCase(); // l을 L로 바꿔서 다시 담아요

console.log(`[${shop}] 주문 영수증`);
console.log(`${menu} ${size} 한 잔, ${price}원`);
console.log("메모:", memo);
console.log("얼음 이야기가 있나요?", memo.includes("얼음"));
console.log("메뉴 이름 글자 수:", menu.length);
console.log("전화번호:", phone, "포인트:", point);
console.log(typeof menu, typeof price, typeof phone, typeof point);
