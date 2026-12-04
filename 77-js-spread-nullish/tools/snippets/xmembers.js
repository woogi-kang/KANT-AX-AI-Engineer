const members = [
  { name: "하늘", phone: "010-1234-5678", address: { city: "서울" } },
  { name: "바다", phone: null },
  { name: "구름", address: { city: "부산" } },
];
for (const m of members) {
  const phone = m.phone ?? "미등록";
  const city = m.address?.city ?? "-";
  console.log(`${m.name} | ${phone} | ${city}`);
}
