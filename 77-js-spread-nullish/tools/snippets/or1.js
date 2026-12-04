const members = [
  { name: "하늘", phone: "010-1234-5678" },
  { name: "바다" },
  { name: "구름", phone: null },
];
for (const m of members) {
  console.log(`${m.name} 전화: ${m.phone || "미등록"}`);
}
