const memo = "얼음 적게, 시럽 추가";
const code = "ame-l";

console.log(`메모 글자 수: ${memo.length}`);
console.log(`얼음 이야기가 있나요? ${memo.includes("얼음")}`);
console.log(`우유 이야기가 있나요? ${memo.includes("우유")}`);

const upper = code.toUpperCase();
console.log(upper);
console.log(upper.split("-"));
